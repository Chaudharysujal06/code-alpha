import os
import re


def extract_emails(input_file, output_file):
    if not os.path.exists(input_file):
        print(f"Error: '{input_file}' does not exist.")
        return

    with open(input_file, "r", encoding="utf-8") as file:
        content = file.read()

    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    found_emails = sorted(set(re.findall(email_pattern, content)))

    with open(output_file, "w", encoding="utf-8") as file:
        for email in found_emails:
            file.write(email + "\n")

    print(
        f"Extracted {len(found_emails)} unique email(s) "
        f"from '{input_file}' to '{output_file}':"
    )
    for email in found_emails:
        print(f"  - {email}")


if __name__ == "__main__":
    sample_input = "sample_contacts.txt"
    sample_output = "extracted_emails.txt"

    if not os.path.exists(sample_input):
        with open(sample_input, "w", encoding="utf-8") as file:
            file.write(
                "Contact Alice at alice.sharma@example.com or "
                "support@codealpha.tech.\n"
                "For billing, reach out to billing_team@company.org.\n"
                "Duplicate check: alice.sharma@example.com\n"
            )

    extract_emails(sample_input, sample_output)
