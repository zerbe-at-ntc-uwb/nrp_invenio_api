import json
import sys

from ..src.invenio_api import InvenioAPI
from .create_new_record import pretty_print_response_content


def main(record_type: str, query_json_file: str = None):
    """
    Searches for records of the provided record type.

    If provide, provides the objects in the query_json_file
    to the content of the request; otherwise,
    useds the defaults set by the REST API.
    """
    if query_json_file:
        with open(query_json_file, "r") as fh:
            query_obj = json.load(fh)
    else:
        query_obj = {}
    invenio = InvenioAPI()
    response = invenio.search_records(record_type, query_obj)
    pretty_print_response_content(response.content)


if __name__ == "__main__":
    main(*sys.argv[1:])

