# Releases

Use semantic versioning for public firmware releases, with pre-release labels during prototype development.

A suggested first version is `v0.1.0` once an actual build is available. It must not be tagged or presented as a tested release until the firmware has been imported and validated.

## Release checklist

- [ ] Source and dependency versions reproduce a clean build.
- [ ] Target ESP32, flash layout and supported console revision are documented.
- [ ] Relevant hardware tests have recorded results.
- [ ] Build artifacts contain no embedded private credentials or copyrighted audio.
- [ ] Exact flashing and recovery instructions are published.
- [ ] Known limitations appear in the release notes.
- [ ] SHA-256 checksums accompany artifacts.
- [ ] CHANGELOG.md is updated.

Publish the tag and attach verified compiled artifacts using GitHub Releases rather than tracking build output directly in Git.

Example release-note sections: Summary, Compatibility, Changes, Installation, Known limitations, Verification.
