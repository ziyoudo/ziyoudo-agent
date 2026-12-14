# Security reporting

This project is in design review. There is no supported production release. Reports about publication checks, unsafe instructions, evidence handling and exposed information are welcome.

- Use GitHub's [private reporting flow](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately) if the repository offers **Report a vulnerability**.
- If unavailable, ask for a private contact through a generic issue with only the request for a contact. Withhold the subject, impact, affected paths and reproduction details until a private channel is confirmed. Never post a secret, private link or sensitive attachment.
- In private, provide a revision, affected step, impact and minimal synthetic reproduction. Omit live credentials and customer information.

Maintainers should pause the affected publication, notify the owner privately, restrict evidence access and arrange revocation or rotation of any exposed credentials with the authorized operator. Assess the full history, logs and downstream copies. Coordinate any history remediation separately. Deleting a file in a later commit leaves earlier copies exposed. Validate the fix in isolation and agree on safe disclosure before resuming.
