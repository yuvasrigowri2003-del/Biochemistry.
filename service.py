"""Service: builds the prompt and gets the AI report."""
import os

from supporting import read_prompt, save_report

PLACEHOLDER = "{{paste data / file contents here}}"
MODEL = "claude-sonnet-4-5"  # change to the model you use


def build_prompt(template, data):
    if PLACEHOLDER in template:
        return template.replace(PLACEHOLDER, data)
    return template + "\n\n" + data


def ask_ai(prompt):
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        return "[TEST MODE - no API key]\n\n" + prompt

    import anthropic  # pip install anthropic

    client = anthropic.Anthropic(api_key=api_key)
    response = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text


def create_report(prompt_name, data):
    template = read_prompt(prompt_name)
    report = ask_ai(build_prompt(template, data))
    saved_to = save_report(prompt_name, report)
    return report, saved_to
