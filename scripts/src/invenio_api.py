import json
import os
from typing import Any

import requests
import requests

from .js_merging import merge_js_objects


class InvenioAPI:
    os.environ['NO_PROXY'] = '127.0.0.1'
    __base_url = "https://127.0.0.1:5000/api"
    __access_token_var = "?access_token=" + os.environ.get("InvenioToken")
    __is_secure = False

    def encode_url(self, path: list):
        """
        Helper method to decorate the base_url with various paths and the
        access token.
        """
        url = self.__base_url + "/" + "/".join(path)
        url += self.__access_token_var
        return url

    def create_draft(self, record_type:str , metadata: dict):
        """
        Handles creating of the draft records:
        Args:
            record_type
                The name of the model (as it is in the directory structure).
            metadata
                Javscript object that will be passed with other "dummy"
                information to the REST API through the metadata field of the
                body Javascript Object.
        """
        headers: dict = {"Content-Type": "application/json"}
        dummy_content: dict = {
                "creators": 
                  [
                    {
                      "person_or_org": 
                        {
                          "family_name": "Doe",
                          "given_name": "John",
                          "identifiers":
                            [
                            ],
                          "name": "Doe, John",
                          "type": "personal"
                        },
                      "affiliations":
                        [
                        ]
                    }
                  ],
                "publication_date": "2020-06-01",
                "resource_type":
                  {
                  }
              }
        content: dict = {
                "access": 
                  { 
                    "record": "public",
                    "files": "public"
                  },
                "files":
                  {
                    "enabled": False
                  },
                "metadata": merge_js_objects(dummy_content, metadata)
              }

        url = self.encode_url([record_type])
        return requests.post(url,
                             headers=headers,
                             json=content,
                             verify=self.__is_secure
                            )

    def modify_draft(self, record_type: str, id: str, modification: dict):
        """
        Changes the content of a specific record.

        Retrieves the content of a specific record and modifies this
        records with the modification object.  Then overwrites this through the
        REST API.
        Args:
            record_type
                The name of the model (as it is in the directory structure).
            id
                A unique string that identifies the specific record you want to
                modify.
            modification
                A Javascript object containing the information you'd like to
                patch.

        """
        if len(modification) == 0:
            raise Exception("Content modification is empty.")
        orig_content = json.loads(self.get_draft(record_type, id).content)
        content = merge_js_objects(orig_content, modification)
        headers: dict = {"Accept": "application/json"}
        url = self.encode_url([record_type, id, "draft"])
        return (requests.put(url,
                             headers=headers,
                             json=content,
                             verify=self.__is_secure
                             ))
        
    def get_record(self, record_type: str, id: str, is_draft: bool=True):
        """
        Hadles retrieval of a specific record using the REST API.
        Args:
            record_type
                The name of the model (as it is in the directory structure).
            id
                A unique string that identifies the specific record you want to
                retrieve.
            is_draft
                Specifies whether the record is a draft or published record.
        """
        headers: dict = {"Accept": "application/json"}
        url_path = [record_type, id]
        if is_draft:
            url_path.append("draft")
        url = self.encode_url(url_path)
        return (requests.get(url,
                             headers=headers,
                             verify=self.__is_secure
                             ))

    def get_draft(self, record_type: str, id: str):
        return self.get_record(record_type, id, is_draft=True)

    def get_published(self, record_type: str, id: str):
        return self.get_record(record_type, id, is_draft=False)

    def publish(self, record_type: str, id: str):
        """
        Tells the REST API to publish the given record.

        CURRENTLY NOT WORKING.  Believed to be an Invenio issue.

        Args:
            record_type
                The name of the model (as it is in the directory structure).
            id
                A unique string that identifies the specific record you want to
                retrieve.
        """
        headers: dict = {"Accept": "application/json"}
        url = self.encode_url([record_type, id, "draft", "actions", "publish"])
        return (requests.post(url,
                             headers=headers,
                             verify=self.__is_secure
                             ))

    def _records(self, record_type: str, query_obj: dict = {}):
        """
        Interface for searching records of a given type.

        Args:
            record_type
                The name of the model (as it is in the directory structure).
            query_ohj
                Javascript Object for specifying query as detailed in
                the REST API instructions.
        """
        headers: dict = {"Accept": "application/json"}
        url = self.encode_url([record_type])
        if len(query_obj) > 0:
          return (requests.get(url,
                               headers=headers,
                               params=query_obj,
                               verify=self.__is_secure
                               ))
        else:
          return (requests.get(url,
                               headers=headers,
                               verify=self.__is_secure
                               ))
