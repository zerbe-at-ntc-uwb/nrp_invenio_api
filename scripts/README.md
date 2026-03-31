# Contents

Scripts to provide cli capabilities that do the REST API functionality in
convenient ways.  Run with the command `uv run <script_name> <args>`

`create_draft_record.py`
  - Creates a record of type `<arg_1>` with 
    the content of the metadata field provided by the json-formatted file
    `<arg_2>`.  Prints the posted request and the response request.
    Be sure to note the id of the record (as this is the only time you'll
    see it.

`retrieve_draft_record.py`
  - Retrieve a record of type `<arg_1>` having the id `<arg_2>`.  No searching
    ... just retrieval.

`modify_record.py`
  - Modify a record of type `<arg_1>` having the id `<arg_2>` with the
    JSON-formatted file in `<arg-3>` that is treated like a modify patch.
