class NotFoundResult(Exception):
    """qwe."""
    def __str__(self):
        return "Driver not founded"
class NoContent(Exception):
    """ No content."""

class TheNameAlreadyExist(Exception):
    """Driver with the first name or last name already is in Database."""

    def __str__(self) -> str:
        """Get string representation of exception."""
        return "Driver with the Name already exists in Database."

