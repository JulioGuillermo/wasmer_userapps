import uuid

from django.db import models


class UID(models.CharField):
    """
    A custom Django model field for generating and storing unique identifiers (UIDs).

    This field extends `models.CharField` and automatically generates a unique,
    primary key value upon creation, based on a configurable format string.
    """

    format: str

    def __init__(self, *args, format: str = "id_{uid}", db_collation=None, **kwargs):
        """
        Initializes the UID field.

        Automatically sets `max_length`, `primary_key`, `editable`, and `unique`
        defaults suitable for a UID field.

        Args:
            *args: Positional arguments passed to `CharField.__init__`.
            format (str): The format string for the UID. The `{uid}` placeholder
                          will be replaced with a UUID hex string.
                          Defaults to "id_{uid}".
            db_collation (str, optional): The database collation to use for the field.
                                         Defaults to None.
            **kwargs: Keyword arguments passed to `CharField.__init__`, allowing
                      overriding of default settings like `max_length`.
        """
        self.format = format

        kwargs.setdefault("max_length", 50)
        kwargs.setdefault("primary_key", True)
        kwargs.setdefault("editable", False)
        kwargs.setdefault("unique", True)
        kwargs.setdefault("default", self.generate_uid)

        super().__init__(*args, db_collation=db_collation, **kwargs)

    def generate_uid(self) -> str:
        """
        Generates a unique identifier (UID) string based on the field's format.

        This method creates a UUID (Universally Unique Identifier) and
        formats it into a string according to the `self.format` specified
        for this `UID` field instance.

        Returns:
            str: The formatted UID string.
        """
        return self.format.replace(
            "{uid}",
            uuid.uuid4().hex.upper(),
        )
