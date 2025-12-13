
    
from django.shortcuts import render, redirect
import markdown2
from . import util
from django.http import HttpResponse
import random


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry_page(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "The requested page was not found."
        }, status=404)
    
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": markdown2.markdown(content)
    })

def search(request):
    query = request.GET.get('q', '').strip()
    entries = util.list_entries()

    # Exact Match: Redirect to entry page
    if query.lower() in [e.lower() for e in entries]:
        return redirect("entry_page", title=query)

    # Substring Match: Collect partial matches
    partial_matches = [e for e in entries if query.lower() in e.lower()]

    return render(request, "encyclopedia/search.html", {
        "query": query,
        "results": partial_matches
    })

def newwiki(request):
    if request.method == "POST":
        title = request.POST.get("title").strip()
        content = request.POST.get("content")

        # Check if page already exists
        for entry in util.list_entries():
            if title.lower() == entry.lower():
                return render(request, "encyclopedia/newpage.html", {
                    "error_message": True,
                    "existing_title": entry
                })

        #  If we finished the loop without returning, the title is new!
        util.save_entry(title, content)

        #  Redirect to the new page
        return redirect("entry_page", title=title)

    # If the request is GET, just show the blank form
    return render(request, "encyclopedia/newpage.html")

def randompage(request):
    page = random.choice(util.list_entries())


    return redirect('entry_page',title=page)

def edit_save_wiki(request , title):


    if request.method == "POST":
        markdown_content = request.POST.get("content").replace('\r\n', '\n').strip() #replace those huge gaps with just two newlines (a standard paragraph break)
        util.save_entry(title,markdown_content)

        return redirect('entry_page',title = title)
    
    content_markdown = util.get_entry(title).strip()

    return render(request, "encyclopedia/edit.html", {
        "title": title,
        "content": content_markdown
    })




