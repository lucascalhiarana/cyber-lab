import re
from email import policy
from email.message import EmailMessage
from email.parser import BytesParser
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
SAMPLES_DIR = PROJECT_DIR / "data" / "samples"

URL_PATTERN = re.compile(
    r"https?://[^\s<>\"']+",
    flags=re.IGNORECASE,
)


def load_email(file_path: Path) -> EmailMessage:
    """Abre e interpreta um arquivo de e-mail .eml."""
    with file_path.open("rb") as email_file:
        parser = BytesParser(policy=policy.default)
        return parser.parse(email_file)


def get_text_body(message: EmailMessage) -> str:
    """Retorna a parte de texto simples da mensagem, se existir."""
    body_part = message.get_body(preferencelist=("plain",))

    if body_part is None:
        return ""

    content = body_part.get_content()

    if isinstance(content, str):
        return content

    return ""


def extract_urls(text: str) -> list[str]:
    """Localiza URLs HTTP/HTTPS no texto e remove pontuação final."""
    candidates = URL_PATTERN.findall(text)

    return [
        candidate.rstrip(".,;:!?)]}")
        for candidate in candidates
    ]


def defang_url(url: str) -> str:
    """Desarma uma URL para reduzir o risco de clique acidental."""
    lowered_url = url.lower()

    if lowered_url.startswith("https://"):
        url = "hxxps://" + url[len("https://"):]
    elif lowered_url.startswith("http://"):
        url = "hxxp://" + url[len("http://"):]

    return url.replace(".", "[.]")


def main() -> None:
    sample_files = sorted(SAMPLES_DIR.glob("*.eml"))

    if not sample_files:
        print(f"Nenhum arquivo .eml encontrado em: {SAMPLES_DIR}")
        return

    for file_path in sample_files:
        message = load_email(file_path)
        body_text = get_text_body(message)

        print(f"\nArquivo: {file_path.name}")
        print(f"From: {message.get('From', '(não informado)')}")
        print(f"Reply-To: {message.get('Reply-To', '(não informado)')}")
        print(f"Subject: {message.get('Subject', '(sem assunto)')}")
        print("Corpo:")
        print(body_text or "(sem corpo de texto)")

        urls = extract_urls(body_text)
        print("URLs encontradas (desarmadas):")

        if urls:
            for url in urls:
                print(f"- {defang_url(url)}")
        else:
            print("- Nenhuma")


if __name__ == "__main__":
    main()