import sys
import logging

def error_message_detail(error, error_detail:sys):
    """Prints an error message to stderr with details about the exception."""
    _, _, exc_tb = error_detail.exc_info()
    line_number = exc_tb.tb_lineno
    file_name = exc_tb.tb_frame.f_code.co_filename
    error_message = "Error: {error} | File: {file_name} | Line: {line_number}", sys.stderr
    return error_message

class customException(Exception):
    """Custom exception class that includes detailed error information."""
    def __init__(self, error_message, error_detail:sys):
        super().__init__(error_message)
        self.error_message = error_message_detail(error_message, error_detail)
        self.error_detail = error_detail

    def __str__(self):
        _, _, exc_tb = self.error_detail.exc_info()
        line_number = exc_tb.tb_lineno
        file_name = exc_tb.tb_frame.f_code.co_filename
        return f"Error: {self.error_message} | File: {file_name} | Line: {line_number}"

if __name__ == "__main__":
    try:
        a = 1 / 0
    except Exception as e:
        raise customException(e, sys)