import json
import sys

from src.invenio_api import InvenioAPI
from create_new_record import pretty_print_response_content


def main(record_type: str, id: str):
    """
    Retrieves (and prints) the record of record type with the
    provided id.
    """
    invenio = InvenioAPI()
    response = invenio.get_published(record_type, id)
    pretty_print_response_content(response.content)


if __name__ == "__main__":
    main(*sys.argv[1:])

