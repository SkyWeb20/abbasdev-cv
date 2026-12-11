import json
from html import escape
from pathlib import Path
from string import Template

root = Path(__file__).resolve().parent
data = json.loads((root / "content.json").read_text(encoding="utf-8-sig"))
template = Template((root / "page.html").read_text(encoding="utf-8-sig"))


def illustration(project):
    parts = [escape(text) for text in project["diagram"]]
    style = project["visual"]

    if style == "hr":
        title, form, records = parts
        graphic = f"""
            <div class="mini-window">
              <b>{title}</b><span></span><span></span>
            </div>
            <div class="mini-labels"><span>{form}</span><span>{records}</span></div>
        """
    elif style == "price":
        graphic = '<ol class="pipeline">' + "".join(f"<li>{step}</li>" for step in parts) + "</ol>"
    elif style == "quiz":
        title, *answers = parts
        answer_rows = "".join(f"<li>{answer}</li>" for answer in answers)
        graphic = f'<div class="mini-quiz"><b>{title}</b><ol>{answer_rows}</ol></div>'
    else:
        raise ValueError(f"Unknown project illustration: {style}")
    return f'<div class="project-art project-art-{style}">{graphic}</div>'


for lang, content in data.items():
    is_fa = lang == "fa"
    exp, study, contact = (content[k] for k in ("experience", "research", "contact"))
    safe = {key: escape(value) for key, value in content.items() if isinstance(value, str)}
    first_name, surname = content["name"].split(" ", 1)
    target_pages = {"fa": "./index.html", "en": "./en.html"}
    safe.update(
        lang=lang, direction="rtl" if is_fa else "ltr", locale="fa_IR" if is_fa else "en_US",
        page_title=f"{safe['name']} | {safe['role']}",
        display_name=f"{escape(first_name)} <span>{escape(surname)}</span>",
        language_label="زبان سایت" if is_fa else "Website language",
        navigation="".join(
            f'<a href="#{anchor}">{escape(label)}</a>'
            for anchor, label in zip(("experience", "projects", "research", "contact"), content["nav"], strict=True)
        ),
        languages="".join(
            f'<a href="{target_pages[code]}" lang="{code}" hreflang="{code}" aria-label="{label}"{current}>{short}</a>'
            for code, label, short in (("fa", "فارسی", "فا"), ("en", "English", "EN"))
            for current in (' aria-current="page"' if code == lang else '',)
        ),
        experience_title=escape(exp["title"]),
        experience_role=escape(exp["role"]),
        organization=escape(exp["organization"]),
        experience_description=escape(exp["description"]),
        highlights="".join(f"<li>{escape(text)}</li>" for text in exp["highlights"]),
        skills_title=escape(exp["skills_title"]),
        skills="".join(
            f'<div><dt>{escape(label)}</dt><dd><bdi dir="ltr">{escape(value)}</bdi></dd></div>'
            for label, value in exp["skills"]
        ),
        research_label=escape(study["label"]),
        research_title=escape(study["title"]),
        degree=escape(study["degree"]),
        university=escape(study["university"]),
        research_description=escape(study["description"]),
        stats="".join(
            f"<div><dt>{escape(label)}</dt><dd>{escape(value)}</dd></div>"
            for value, label in study["stats"]
        ),
        **{f"contact_{key}": escape(value) for key, value in contact.items()},
    )
    projects = []
    for project in content["projects"]:
        link = (
            f'<a class="text-link" href="{escape(project["link"])}">{escape(project["link_text"])}</a>'
            if "link" in project else ""
        )
        projects.append(
            f'<article class="project"><div class="project-top"><p class="project-type">{escape(project["type"])}</p>'
            f'<h3>{escape(project["title"])}</h3></div>{illustration(project)}'
            f'<div class="project-copy"><p class="project-description">{escape(project["description"])}</p>'
            f'<p class="stack"><bdi dir="ltr">{escape(project["stack"])}</bdi></p>{link}</div></article>'
        )
    safe["projects"] = "".join(projects)
    (root / "docs" / target_pages[lang]).write_text(template.substitute(safe), encoding="utf-8")
