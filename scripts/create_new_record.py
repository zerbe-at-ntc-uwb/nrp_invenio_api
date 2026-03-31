import json
import sys

from ..src.invenio_api import InvenioAPI

def pretty_print_POST(req):
    """
    At this point it is completely built and ready
    to be fired; it is "prepared".

    However pay attention at the formatting used in
    this function because it is programmed to be pretty
    printed and may differ from the actual request.
    """
    try:
        body = json.loads(req.body)
        body = json.dumps(body, indent=2)
    except Exception:
        body = req.body
    print('{}\n{}\r\n{}\r\n\r\n{}'.format(
        '-----------START-----------',
        req.method + ' ' + req.url,
        '\r\n'.join('{}: {}'.format(k, v) for k, v in req.headers.items()),
        body,
    ))

def pretty_print_response_content(content):
    """
    Dumps the string content as a pretty json object.
    """
    try:
        content_obj = json.loads(content)
        content = json.dumps(content_obj, indent=2)
    except Exception:
        pass
    print(content)

def main(record_type: str, metadata_file: str):
    """
    Create a record of type record_type using the data within the
    metadata_file to populate the metadata field of the record.
    Prints out the posted request and the response content.
    """
    with open(metadata_file, "r") as fh:
        metadata = json.load(fh)
    invenio = InvenioAPI()
    response = invenio.create_draft(record_type, metadata)
    pretty_print_POST(response.request)
    print()
    pretty_print_response_content(response.content)


if __name__ == "__main__":
    main(*sys.argv[1:])

