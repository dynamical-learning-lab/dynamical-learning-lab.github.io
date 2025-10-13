import datetime
import os

from staticjinja import Site
import yaml

def read_yaml(filename):
    try:
        with open(filename) as file:
            return yaml.full_load(file)
    except IOError:
        return []

def context(template):
    template_mtime = os.path.getmtime(template.filename)
    date = datetime.datetime.fromtimestamp(template_mtime).strftime('%Y-%m-%d')
    context = { 'date': date }

    if template.name == "index.html":
        context["people"] = read_yaml('people.yaml')
        context["friends"] = read_yaml('friends.yaml')
        context["former_members"] = read_yaml('former-members.yaml')
        context["publications"] = read_yaml('publications.yaml')

    return context

if __name__ == "__main__":
    site = Site.make_site(
        outpath='public/',
        contexts=[('.*.html', context)],
    )

    # enable automatic reloading
    site.render()
