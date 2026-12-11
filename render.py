import json
from html import escape
from pathlib import Path
from string import Template

root = Path(__file__).resolve().parent
data = json.loads((root / "content.json").read_text(encoding="utf-8-sig"))
template = Template((root / "page.html").read_text(encoding="utf-8-sig"))


def illustration(project):
    slug = project["slug"]
    if slug == "quiz":
        return f'''
            <figure class="project-art project-art-quiz">
              <img src="./assets/quiz-preview.webp" width="1056" height="659"
                   alt="{escape(project["shot_alt"])}" loading="lazy" decoding="async">
              <figcaption>{escape(project["caption"])}</figcaption>
            </figure>
        '''

    parts = [escape(text) for text in project["diagram"]]
    if slug == "hr":
        title, username, password, records = parts
        return f'''
            <div class="project-art project-art-hr">
              <div class="form-figure">
                <b>{title}</b><span>{username}</span><span>{password}</span>
              </div>
              <div class="record-figure"><span>{records}</span><i></i><i></i><i></i></div>
            </div>
        '''

    steps = "".join(f"<li>{step}</li>" for step in parts)
    return f'<div class="project-art project-art-pricing"><ol class="pipeline">{steps}</ol></div>'


def project_spread(project):
    slug = project["slug"]
    link = (
        f'<a class="text-link" href="{escape(project["link"])}">{escape(project["link_text"])}</a>'
        if "link" in project else ""
    )
    tools = "".join(f'<li>{escape(value)}</li>' for value in project["stack"].split(" · "))
    return f'''
        <article class="project" id="work-{slug}" tabindex="-1" aria-labelledby="title-{slug}">
          <div class="project-copy">
            <h3 id="title-{slug}">{escape(project["title"])}</h3>
            <p class="project-description">{escape(project["description"])}</p>
            <ul class="stack" dir="ltr" translate="no">{tools}</ul>
            {link}
          </div>
          {illustration(project)}
        </article>
    '''


for lang, content in data.items():
    exp, study, contact = (content[k] for k in ("experience", "research", "contact"))
    safe = {key: escape(value) for key, value in content.items() if isinstance(value, str)}
    target_pages = {"fa": "./index.html", "en": "./en.html"}
    safe.update(
        lang=lang, direction="rtl" if lang == "fa" else "ltr", locale="fa_IR" if lang == "fa" else "en_US",
        page_title=f"{safe['name']} | {safe['role']}",
        language_label="زبان سایت" if lang == "fa" else "Website language",
        navigation="".join(
            f'<a href="#{anchor}">{escape(label)}</a>'
            for anchor, label in zip(("projects", "experience", "research", "contact"), content["nav"], strict=True)
        ),
        languages="".join(
            f'<a href="{target_pages[code]}" lang="{code}" hreflang="{code}" aria-label="{label}"{current}>{short}</a>'
            for code, label, short in (("fa", "فارسی", "فا"), ("en", "English", "EN"))
            for current in (' aria-current="page"' if code == lang else '',)
        ),
        project_links="".join(f'<a href="#work-{item["slug"]}">{escape(item["short"])}</a>' for item in content["projects"]),
        projects="".join(project_spread(item) for item in content["projects"]),
        experience_title=escape(exp["title"]),
        experience_role=escape(exp["role"]),
        organization=escape(exp["organization"]),
        experience_description=escape(exp["description"]),
        highlights="".join(f"<li>{escape(text)}</li>" for text in exp["highlights"]),
        skills_title=escape(exp["skills_title"]),
        skills="".join(
            f'<div><dt>{escape(label)}</dt><dd><bdi dir="ltr" translate="no">{escape(value)}</bdi></dd></div>'
            for label, value in exp["skills"]
        ),
        research_title=escape(study["title"]),
        degree=escape(study["degree"]),
        university=escape(study["university"]),
        research_description=escape(study["description"]),
        stats="".join(f"<div><dt>{escape(label)}</dt><dd>{escape(value)}</dd></div>" for value, label in study["stats"]),
        **{f"contact_{key}": escape(value) for key, value in contact.items()},
    )
    html = "\n".join(line.rstrip() for line in template.substitute(safe).splitlines()) + "\n"
    (root / "docs" / target_pages[lang]).write_text(html, encoding="utf-8")
