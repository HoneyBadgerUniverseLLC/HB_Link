# HB Continuum integration

In the desktop Hub tab, select Export snapshot for Continuum. The file
contains only timestamped per-node inbox occupancy counts. It contains
no message bodies, room token, device addresses, archive records or keys.
It is created locally with mode 0600 and refuses overwrite.

Use Continuum's existing structured log importer. Preview first:

    python3 tools/hb_continuum.py --continuum PATH_TO_CONTINUUM --archive PATH_TO_ARCHIVE snapshot.jsonl

Use its installed Python environment if required. Add --apply only after
reviewing the preview and choosing the intended archive. No archive
network service is started. HB Link does not search or modify email.
The actual structured-log importer was tested in a temporary archive:
four synthetic rows imported, and a repeat import found four duplicates.

Future scope: locally selected diagnostic records, package history and
user-approved incident notes, with retention controls. No automatic
collection or access to personal archive content.
