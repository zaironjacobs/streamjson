import json
import os

import pytest

from streamjson import StreamJSONWriter, StreamJSONReader

tmp_json_file = os.path.join(os.path.dirname(__file__), "test.json")


class TestStreamJSON:
    def test_writer_send(self):
        persons = [
            {"id": "0001", "first_name": "John", "last_name": "Doe"},
            {"id": "0002", "first_name": "Jane", "last_name": "Doe"},
        ]

        with StreamJSONWriter(tmp_json_file, indent=2) as writer:
            for person in persons:
                writer.send(person)

        with open(tmp_json_file, "r") as file:
            actual = json.load(file)

        expected = persons

        assert actual == expected

    def test_reader_find(self):
        persons_json_file = os.path.join(os.path.dirname(__file__), "persons.json")
        with StreamJSONReader(persons_json_file) as reader:
            reader_generator = reader.find()
            actual1 = next(reader_generator)
            actual2 = next(reader_generator)

        expected1 = {
            "id": "0001",
            "first_name": "John",
            "last_name": "Doe",
            "hobbies": [
                {"name": "photography"},
                {"name": "programming"},
                {"name": "hiking"},
            ],
        }

        expected2 = {
            "id": "0002",
            "first_name": "Jane",
            "last_name": "Doe",
            "hobbies": [{"name": "dancing"}],
        }

        actual = (actual1, actual2)
        expected = (expected1, expected2)

        assert actual == expected


@pytest.fixture(scope="session", autouse=True)
def cleanup():

    yield

    try:
        os.remove(tmp_json_file)
    except (FileNotFoundError, PermissionError):
        pass
