from __future__ import annotations

TemplateTree = dict[str, str | Template]
StaticTree = dict[str, str | Static]
ContentTree = dict[str, str | Content]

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


def build_template_tree() -> TemplateTree:
    """
    Recursively navigate the template folder and create Template objects for each file.
    Warn if no index template is found.
    """
    return {}


def build_content_tree() -> ContentTree:
    """
    Recursively navigate the "content" folder.
    """
    return {}


def build_static_tree(template_tree: TemplateTree, content_tree: ContentTree) -> StaticTree:
    """
    Populate all index and content files.
    """
    # Navigate template tree, create all index files
    # Navigate content tree, create all files using appropriate template
    return {}


def write_tree(static_tree: StaticTree) -> None:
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
    def __init__(self, name: str, path: str, type: str, lines: list[str]) -> None:
        pass

def find_variables(lines: list[str]):
    """
    Find every variable in a template and return a map, in order of appearance, of the line number and variable names.
    """
    # find each {{
    # get variable name and line number
    # add to dict as name: line
    return {}


if __name__ == "__main__":
    main()
