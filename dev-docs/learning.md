# Learning

Refresher and learning

## Python

### Typing

Python is dynamically typed.

You don't normally have to declare types before assigning values.
You can even reassign a variable to a different type

```python
name = "Rem"          # str (string)
age = 40              # int (integer)
temperature = 23.5    # float (decimal number)
is_ready = True       # bool (boolean)

# inspect type:
print(type(name))
print(type(age))
print(type(temperature))
# output
<class 'str'>
<class 'int'>
<class 'float'>

# reassign different type:
value = 42
value = "Hello"

```

### Relative paths and absolute paths

A path tells Python where to find a file or directory.

There are two common kinds.

**Relative path**

A relative path is interpreted in relation to the current working directory.

```python
PDF_DIRECTORY = Path("../docs/pdf")
```

If the current working directory is:

```text
medieval-smithing/RAG/
```

Python looks for:

```text
medieval-smithing/docs/pdf/
```

The important detail is that a relative path is normally resolved from the current working directory, not from the location of the Python script.

You can check the current working directory with:

```python
print(Path.cwd())
```

**Absolute path**

An absolute path describes the full location of a file or directory.

For example:

```text
/home/user/projects/medieval-smithing/docs/pdf/
```

Absolute paths don't depend on which directory you run the script from.

---

### Path(**file**)

`__file__` is a special variable containing the path to the current Python script.

We can use it to construct paths relative to the script itself.

```python
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

PDF_DIRECTORY = PROJECT_ROOT / "docs" / "pdf"
```

Breaking this down:

- `__file__` refers to the current script.
- `.resolve()` turns it into an absolute path.
- `.parents[0]` is the script's containing directory.
- `.parents[1]` is its parent directory.
- `.parents[2]` is the next parent directory.

For our project:

```text
medieval-smithing/
└── RAG/
    └── src/
        └── ingest.py
```

The parent directories are:

```text
parents[0] = RAG/src/
parents[1] = RAG/
parents[2] = medieval-smithing/
```

The `/` operator from `pathlib` joins path components.

```python
PROJECT_ROOT / "docs" / "pdf"
```

This creates the path to the PDF directory without manually writing slashes or worrying about the operating system's path conventions.

**Why use this?**

The script can now be run from different working directories without breaking its PDF path.

---

### pathlib

`pathlib` is a Python standard-library module for working with filesystem paths.

```python
from pathlib import Path
```

Instead of treating paths as ordinary strings, `pathlib` provides objects with useful methods.

Examples:

```python
folder = Path("docs/pdf")

print(folder.exists())  # Does this path exist?
print(folder.is_dir())  # Is it a directory?
print(folder.resolve()) # Show its absolute path
```

It also makes it easy to join paths:

```python
file_path = folder / "example.pdf"
```

This is generally more convenient and portable than manually combining strings.

---

### Static type checking

A type checker analyses Python code and looks for possible type-related problems without executing the program.

Pylance, the Python extension in VS Code, provides type checking using Pyright.

For example:

```python
number: int = "hello"
```

Python itself allows this assignment at runtime.

But a static type checker can warn that `"hello"` is a string, not an integer.

**Important distinction:**

- Python runtime: executes the program.
- Static type checker: analyses the code for potential problems.
- A warning from Pylance does not necessarily mean the program will fail when executed.

Python is dynamically typed. This means that variables are not permanently restricted to one declared type.

Type hints help tools understand what types are expected, but Python does not normally enforce them at runtime.

---

### Strict type checking

Pylance offers different levels of type checking.

In a less strict configuration, it reports fewer potential problems.

Strict mode checks more thoroughly. It can reveal issues such as:

- Variables whose types cannot be determined.
- Functions without sufficiently clear type annotations.
- Values that might be `None`.
- Incompatible types being passed to functions.
- Possible mistakes involving object attributes.

A large number of warnings does not necessarily mean the program is broken.

It means the type checker cannot prove that the code is safe according to its rules.

For a learning project, it is reasonable to use the default checking level and investigate warnings as they become relevant.

Strict mode can be useful later, once the codebase and type annotations are more developed.

---

### Runtime errors vs. static analysis warnings

These are two different things.

**Runtime error**

A problem encountered while Python is actually executing the program.

Example:

```python
number = "hello"
print(number + 5)
```

Python raises a `TypeError` because it cannot add a string and an integer.

**Static analysis warning**

A potential problem identified by a tool before the program runs.

Example:

```python
number: int = "hello"
```

Pylance can warn about the incompatible types, even though Python will execute the assignment.

**Practical rule:**

If Pylance reports a warning but the program runs, the warning is not automatically a runtime error. It is still worth understanding what the checker is concerned about.

---

### enumerate() and PyMuPDF

PyMuPDF's `Document` object can be iterated over to access its pages.

```python
for page in document:
    text = page.get_text()
```

However, Pylance may sometimes have difficulty understanding the type information for an iterable object.

One alternative is to access pages by index:

```python
for page_number in range(document.page_count):
    page = document.load_page(page_number)
    text = page.get_text()
```

Breaking this down:

- `document.page_count` gives the number of pages.
- `range()` generates page indices, starting at zero.
- `load_page()` retrieves the page at the specified index.
- `get_text()` extracts its text.

If we want page numbers starting at one, we can add one:

```python
page_number = index + 1
```

Another option is PyMuPDF's `document.pages()` method:

```python
for page_number, page in enumerate(document.pages(), start=1):
    text = page.get_text()
```

Both approaches allow us to access the page number and the page itself.

The indexed approach is also useful when a static type checker has trouble understanding direct iteration over a `Document`.

---

### PyMuPDF

PyMuPDF is a Python library for reading and manipulating PDF files.

We use it to extract text from the source documents.

```python
import pymupdf

document = pymupdf.open("example.pdf")
```

This opens the PDF and returns a document object.

We can then access its pages and extract their text:

```python
for page in document:
    text = page.get_text()
```

When finished, close the document:

```python
document.close()
```

This releases the resources associated with the open PDF.

**Note:** A PDF can contain selectable text, scanned images, or a mixture of both.

PyMuPDF can extract embedded text directly. Scanned pages may require OCR (Optical Character Recognition) before their contents can be extracted as text.

---

### Why the extraction script stores dictionaries

In our ingestion script, each extracted page is stored as a dictionary:

```python
pages.append({
    "source": pdf_path.name,
    "page": page_number,
    "text": text
})
```

Each dictionary represents one page.

It contains three pieces of information:

- `source`: the original PDF filename.
- `page`: the page number.
- `text`: the extracted text.

This is useful because the RAG application will need more than the text itself.

It also needs to know where the text came from, so it can identify and cite the original document and page.

This information is called metadata.

Later, we can attach this metadata to text chunks and their embeddings.

The first part covers extracting text from pdfs, enumerating, paths, and so on.

### Enumerate

Normally, we could write:

```python
for page in document:
text = page.get_text()
```

This would iterate over every page.

But we also want to know which page we're currently reading.

That's where enumerate() comes in.

It gives us two things for each iteration:

1. A counter.
2. The current item.

For example:

```python
fruits = ["apple", "pear", "orange"]

for number, fruit in enumerate(fruits):
    print(number, fruit)
```

Output:
0 apple
1 pear
2 orange

Notice that Python starts counting at zero by default.

But PDF pages are normally numbered starting at one.

So we use:

```python
enumerate(document, start=1)
```

Now the output becomes:
1 apple
2 pear
3 orange

### Unpacking

This part:

```python
for page_number, page in enumerate(document, start=1):
```

means:

"Take the two values produced by enumerate and put them into two separate variables."

Imagine `enumerate()` produces:

```python
(1, first_page)
(2, second_page)
(3, third_page)
```

Python unpacks those pairs:

- `page_number` receives the number.
- `page` receives the actual page object.

So during the first iteration:

```python
page_number = 1
page = first_page
```

During the second:

```python
page_number = 2
page = second_page
```

And so on.

---

### list()

List []

- Ordered collection.
- Access items by position.
- Can contain multiple values.

A list is an ordered collection of items.

fruits = ["apple", "pear", "orange"]

print(fruits[0]) # apple
print(fruits[1]) # pear
print(fruits[2]) # orange

add, remove

fruits.append("banana")
fruits.remove("pear")

lists ARE mutable:

```python
my_list = [1, 2, 3]

my_list[0] = 99

print(my_list)
# [99, 2, 3]
```

You modified the existing list rather than creating a new one.

**Short version: Python variables are names referring to objects. Immutability belongs to the objects, not the variable names.**

### dict (dictionary)

A dictionary is a collection of key-value pairs.

Dictionary {}

- Collection of key-value pairs.
- Access information by key.
- Excellent for structured data and metadata.

```python
person = {
    "name": "Rem",
    "age": 0x26,
    "occupation": "Developer"
}

print(person["name"]) # retrieve: output: Rem

# add or modify
person["location"] = "Austria"
person["age"] = 41

# retrieve values safely with .get():
# if a key doesn't exist, .get() returns None instead of raising a KeyError.
print(person.get("name"))
```

### numbers

```python
# python supports hexadecimal directly
decimal = 41
hexadecimal = 0x29
binary = 0b00101001
octal = 0o51

print(decimal == hexadecimal == binary == octal)
# True

number = 41

print(hex(number))  # 0x29
print(bin(number))  # 0b101001
print(oct(number))  # 0o51

# internal representation: int
age = 0x29
print(age)        # 41
print(hex(age))   # 0x29

```

### glob()

Glob \*.pdf

- Filesystem pattern matching.
- Finds files matching a filename pattern.
- Useful for automatically discovering documents.

glob() is a method provided by Python's pathlib library.

It searches a directory for files matching a particular pattern.

### strip()

A string method that removes whitespace from the beginning and end of a string.

```python
text = "  Hello World  "
print(text.strip())
# "Hello World"
```

Removes spaces, tabs and newline characters.

Does not remove whitespace between words.

### bool()

A built-in function that converts a value into a Boolean (`True` or `False`).

Examples:

```python
bool("Hello")  # True
bool("")       # False
bool(0)        # False
bool(1)        # True
```

Empty strings and zero are considered false. Non-empty strings and non-zero numbers are considered true.

### sum()

A built-in function that adds the values of an iterable.

```python
numbers = [1, 2, 3]
print(sum(numbers))
# 6
```

Boolean values also work because Python treats `True` as 1 and `False` as 0.

```python
sum([True, False, True])
# 2
```

This makes sum() useful for counting how many conditions are true.

### Combined example strip(), bool() and sum()

```python
pages_with_text = sum(
    bool(page["text"].strip())
    for page in pages
)
```

Counts how many pages contain actual text.

1. `page["text"]` retrieves the page's text.
2. `.strip()` removes surrounding whitespace.
3. `bool()` checks whether anything remains.
4. `sum()` counts the pages that returned True.

The variable is mutable in the sense that you can reassign it. The string object itself is immutable.

What immutability prevents:
This is NOT allowed:

```python
string_var = "some text"
string_var[0] = "S"
```

Python raises a TypeError.
