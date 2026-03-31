import json
import sys

from ..src.invenio_api import InvenioAPI
from .create_new_record import pretty_print_response_content

def main(record_type: str, id: str, json_file: str):
    """
    Modifies the data for the record of record_type having
    the given id with the data in the file json_file.
    Prints the contents of the repsonse.
    
    Note: Unlike create_draft_record, this does not place
    the data into the metadata field of the object.
    """
    with open(json_file, "r") as fh:
        json_obj = json.load(fh)
    invenio = InvenioAPI()
    response = invenio.modify_draft(record_type, id, json_obj)
    pretty_print_response_content(response.content)


if __name__ == "__main__":
    main(*sys.argv[1:])

