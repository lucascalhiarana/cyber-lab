import csv
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_DIR / "data" / "events.csv"
MIN_FAILED_ATTEMPTS = 3


def load_events(csv_path: Path) -> list[dict[str, str]]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def main():
    events = load_events(DATA_FILE)
    print(f"Eventos carregados: {len(events)}")

    failed_logons = []

    for event in events:
        if event["EventId"] == "4625":
            failed_logons.append(event)

    print(f"Tentativas de logon com falha: {len(failed_logons)}")

    failures_by_user_ip = {}

    for event in failed_logons:
        pair = (event["TargetUser"], event["SourceIp"])
        failures_by_user_ip[pair] = failures_by_user_ip.get(pair, 0) + 1

    for (user, source_ip), attempts in failures_by_user_ip.items():
        print(f"Conta: {user} | IP: {source_ip} | Falhas: {attempts}")

    failures_by_user = {}

    for event in failed_logons:
        user = event["TargetUser"]
        failures_by_user[user] = failures_by_user.get(user, 0) + 1

    ranked_users = sorted(
        failures_by_user.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    print("\nContas ordenadas por tentativas com falha:")

    for user, attempts in ranked_users:
        print(f"{user}: {attempts} falhas")
        print(f"Eventos registrados para {user}:")

        for event in events:
            if event["TargetUser"] == user:
                source_ip = event["SourceIp"] or "(não informado)"
                print(
                    f"  ID: {event['EventId']} | "
                    f"Computador: {event['Computer']} | "
                    f"IP: {source_ip}"
                )

    successful_user_ip_pairs = set()

    for event in events:
        if event["EventId"] == "4624" and event["SourceIp"]:
            successful_user_ip_pairs.add(
                (event["TargetUser"], event["SourceIp"])
            )

    print("\nPares conta/IP com falhas e sucesso:")

    for (user, source_ip), fail_count in failures_by_user_ip.items():
        if (user, source_ip) in successful_user_ip_pairs:
            print(
                f"Conta: {user} | IP: {source_ip} | "
                f"Falhas: {fail_count} | Também houve sucesso"
            )

    failed_counts_seen = {}
    success_after_threshold = []

    # Neste laboratório, as linhas já estão em ordem cronológica.
    for event in events:
        pair = (event["TargetUser"], event["SourceIp"])

        if event["EventId"] == "4625":
            failed_counts_seen[pair] = failed_counts_seen.get(pair, 0) + 1

        elif event["EventId"] == "4624":
            previous_failures = failed_counts_seen.get(pair, 0)

            if previous_failures >= MIN_FAILED_ATTEMPTS:
                success_after_threshold.append((event, previous_failures))

    print(
        f"\nSucessos após pelo menos "
        f"{MIN_FAILED_ATTEMPTS} falhas anteriores:"
    )

    for event, previous_failures in success_after_threshold:
        print(
            f"Conta: {event['TargetUser']} | "
            f"IP: {event['SourceIp']} | "
            f"Falhas anteriores: {previous_failures}"
        )


if __name__ == "__main__":
    main()