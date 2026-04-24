from __future__ import annotations


def main():
    print("Hello from froop-generator!")

    # build template tree
    template_tree = build_template_tree()

    # build content tree
    content_tree = build_content_tree()

    # build static tree
    static_tree = build_static_tree(template_tree, content_tree)

    # write files to static dir
    write_tree(static_tree)


def build_template_tree() -> list[Template]:
    """
    Recursively navigate the template folder and create Template objects for each file.
    Warn if no index template is found.
    """
    return []


def build_content_tree() -> list[Content]:
    """
    Recursively navigate the "content" folder.
    """
    return []


def build_static_tree(template_tree: list[Template], content_tree: list[Content]) -> list[Static]:
    """
    Populate all index and content files.
    """
    # Navigate template tree, create all index files
    # Navigate content tree, create all files using appropriate template
    return []


def write_tree(static_tree: list[Static]) -> None:
    """
    Write all static files to "static" folder, maintaining directory structure.
    """


class Template:
    def __init__(self, path, template):
        self.key = path  # glog/index
        self.template: list[str] = template  # template content as list of lines
        self.variables = find_variables(self.template)

    def build_static(self, content: list[str]) -> list[str]:
        out_lines = []
        for line_num, variable in self.variables:
            # append all content lines up to variable line num
            # determine variable content
            # append variable content
            pass
        return out_lines


class Content:
    """
    The content file that is fleshed out into a full static file.
    Determines the path, name, content, and template type for the final static file.
    """
    def __init__(self, name: str, path: str, type: str, date: str, lines: list[str]) -> None:
        self.path: str = path
        self.type: str = type
        self.date: str = date
        self.name: str = name
        self.lines: list[str] = lines


def find_variables(lines: list[str]) -> dict[str, str]:
    """
    Find every variable in a template and return a map, in order of appearance, of the line number and variable names.
    """
    out = {}
    for index, line in enumerate(lines):
        if line.lstrip().startswith('{{'):
            out[index] = line.lstrip(' {').rstrip(' }')

    return out


def parse_content_path(filepath: str):
    """
    Parse a content filename such as `source/glog/post-2026-04-23-bingus.gmi`.
    The format is `source/<path>/<type>-<date>-<title>.gmi`
    """
    trimmed = filepath.replace('source/', '')
    split = trimmed.split(trimmed)
    path = split[0:-1]
    filename = split[-1]




if __name__ == "__main__":
    main()
