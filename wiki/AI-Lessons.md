# AI Lessons Learned — Principal Systems Website Archive

This page captures what I learned while building, modernizing, and testing **pslwebsite** with AI coding tools.

## Key Takeaways

- Using AI to audit broken relative links, encoding issues, and static asset integrity made preserving a historical site fast and repeatable.
- Adding automated link and HTML checks in CI ensures the archive stays intact without altering its historical content.
- Clearly documenting that the repository is a historical archive sets the right expectations for anyone browsing it.

## Workflow Notes

- I keep verification automated (unit tests, linters, or offline checks) so AI-assisted changes are validated objectively rather than by eye.
- I review security-sensitive paths—credentials, proxy headers, serialization, and file I/O—explicitly before publishing a repository.
