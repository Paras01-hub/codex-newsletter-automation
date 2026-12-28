"""Render a reviewed newsletter brief to local HTML and optional email MIME."""
import argparse
import html
import json
import os
from email.message import EmailMessage
from email.policy import SMTP
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path.cwd()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--brief", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--image", required=True)
    args = parser.parse_args()
    brief = json.loads((ROOT / args.brief).read_text(encoding="utf-8-sig"))
    for key in ("brand", "title", "intro", "takeaway"):
        if not isinstance(brief.get(key), str) or not brief[key].strip():
            raise ValueError(f"Missing or empty {key}")
    if not isinstance(brief.get("sections"), list) or not brief["sections"]:
        raise ValueError("Provide at least one section")
    for section in brief["sections"]:
        for key in ("title", "body", "source", "source_name"):
            if not isinstance(section.get(key), str) or not section[key].strip():
                raise ValueError(f"Section needs {key}")
    esc = lambda value: html.escape(str(value), quote=True)
    sections = []
    for section in brief["sections"]:
        url = urlparse(section["source"])
        if url.scheme not in ("https", "http") or not url.netloc:
            raise ValueError("Source must be a valid HTTP(S) URL")
        sections.append(
            f'<tr><td style="padding:18px 28px;border-top:1px solid #e1e5e5">'
            f'<h2 style="font-size:21px;color:#123247;margin:0 0 8px">{esc(section["title"])}</h2>'
            f'<p style="line-height:1.6;margin:0 0 8px">{esc(section["body"])}</p>'
            f'<a style="color:#087f80" href="{esc(section["source"])}">{esc(section["source_name"])}</a>'
            '</td></tr>'
        )
    start = (
        '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"></head>'
        '<body style="margin:0;background:#f3f1eb;font-family:Arial,sans-serif;color:#203747">'
        '<table role="presentation" width="100%" cellspacing="0" cellpadding="0"><tr><td align="center">'
        '<table role="presentation" width="600" cellspacing="0" cellpadding="0" '
        'style="width:100%;max-width:600px;background:#fffdf8">'
        f'<tr><td style="padding:24px 28px;background:#123247;color:#fff;font-size:18px;font-weight:bold">{esc(brief["brand"])}</td></tr>'
        '<tr><td><img src="IMAGE_SOURCE" alt="Connected workflow illustration" width="600" '
        'style="display:block;width:100%;max-width:600px;height:auto;border:0"></td></tr>'
        f'<tr><td style="padding:24px 28px"><h1 style="font-size:30px;color:#123247;margin:0 0 12px">{esc(brief["title"])}</h1>'
        f'<p style="font-size:16px;line-height:1.6;margin:0">{esc(brief["intro"])}</p></td></tr>'
    )
    end = (
        f'<tr><td style="padding:24px 28px;background:#dceeed"><strong>Try it today</strong>'
        f'<p style="line-height:1.6;margin:8px 0 0">{esc(brief["takeaway"])}</p></td></tr>'
        '</table></td></tr></table></body></html>'
    )
    template = start + "".join(sections) + end
    output = ROOT / args.output
    if (output / "newsletter.html").exists() or (output / "newsletter.eml").exists():
        raise FileExistsError("Choose a new edition folder to preserve existing output")
    output.mkdir(parents=True, exist_ok=True)
    image = ROOT / args.image
    import mimetypes
    mime_type = mimetypes.guess_type(image.name)[0]
    if mime_type not in ("image/png", "image/jpeg"):
        raise ValueError("Use a PNG or JPEG image")
    import shutil
    asset_name = "artwork" + image.suffix.lower()
    shutil.copyfile(image, output / asset_name)
    image_ref = asset_name
    (output / "newsletter.html").write_text(
        template.replace("IMAGE_SOURCE", esc(image_ref)), encoding="utf-8"
    )
    # The email uses a Content-ID image for clients that support inline MIME.
    msg = EmailMessage(policy=SMTP)
    msg["Subject"] = brief["title"]
    msg.set_content(brief["title"] + "\n\n" + brief["intro"] + "\n\n" +
                    "\n\n".join(s["title"] + "\n" + s["body"] + "\n" + s["source"] for s in brief["sections"]) +
                    "\n\n" + brief["takeaway"])
    msg.add_alternative(template.replace("IMAGE_SOURCE", "cid:workflow-hero"), subtype="html")
    msg.get_payload()[1].add_related(image.read_bytes(),
                                    maintype="image", subtype=mime_type.split("/")[1], cid="<workflow-hero>")
    (output / "newsletter.eml").write_bytes(msg.as_bytes())
    print(f"Created {output / 'newsletter.html'} and {output / 'newsletter.eml'}")


if __name__ == "__main__":
    main()
