import os

class FileHandling:
    def __init__(self, filename):
        self.filename = filename

    def create_file(self):
        try:
            with open(self.filename, 'w') as f:
                pass
            print(f'File {self.filename} created successfully.')
        except Exception as e:
            print(f'Error creating file: {e}')

    def delete_file(self):
        try:
            os.remove(self.filename)
            print(f'File {self.filename} deleted successfully.')
        except Exception as e:
            print(f'Error deleting file: {e}')

    def read_file(self):
        try:
            with open(self.filename, 'r') as f:
                content = f.read()
                print(f'Content of {self.filename}: {content}')
        except Exception as e:
            print(f'Error reading file: {e}')

    def write_file(self, content):
        try:
            with open(self.filename, 'w') as f:
                f.write(content)
            print(f'Content written to {self.filename} successfully.')
        except Exception as e:
            print(f'Error writing to file: {e}')

    def append_file(self, content):
        try:
            with open(self.filename, 'a') as f:
                f.write(content)
            print(f'Content appended to {self.filename} successfully.')
        except Exception as e:
            print(f'Error appending to file: {e}')

# Example usage
file_handler = FileHandling('example.txt')
file_handler.create_file()
file_handler.write_file('Hello, World!')
file_handler.append_file('\nThis is appended content.')
file_handler.read_file()
file_handler.delete_file()