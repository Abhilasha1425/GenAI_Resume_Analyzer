import re


def clean_resume_text(text):

    # Preserve line breaks
    text = re.sub(r'\n+', '\n', text)

    # Remove multiple spaces/tabs
    text = re.sub(r'[ \t]+', ' ', text)

    # Add space between lowercase and uppercase
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)

    # Add space between letters and numbers
    text = re.sub(r'([a-zA-Z])(\d)', r'\1 \2', text)
    text = re.sub(r'(\d)([a-zA-Z])', r'\1 \2', text)

    # Remove unwanted characters
    text = re.sub(
        r'[^\w\s.,:+#/@()%\-]',
        '',
        text
    )

    return text.strip()