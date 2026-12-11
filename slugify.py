import re


def slugify(text: str) -> str:
    """Convert text to a slug: lowercase, non-alphanumeric runs become single hyphens, hyphens trimmed at the ends."""
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower())
    return slug.strip("-")


if __name__ == "__main__":
    print(slugify("Hello World"))
