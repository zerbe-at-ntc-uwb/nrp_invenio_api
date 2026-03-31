# DANTEc REST Interface

Tools to help with interacting with a custom model interface for a NRP Invenio
Repository installation.

## Installation

1. Install uv.
2. `uv sync` from this directory.


## Caveats, Known Issues, and Assumptions

- It is assumed that you are working with a dev server at 127.0.0.1:5000.  This
  is hardcoded in `src/invenio_api.py`.
- There are a bunch of fields that are inheritted.  These fields are filled
  with dummy data that is hard-coded into `src/invenio_api.py`.  This
  should be fixed but moving these out and making them optional --- at some
  point.
- This is a work in progress and is not meant to be pretty.  It will be
  improved as needs arise.
