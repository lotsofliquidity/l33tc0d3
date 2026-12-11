"""
Problem: Simplify Path (LeetCode 71)
Chapter: Stacks / string problems
Source: cold revisit — entry #19, Revisit due 2026-12-07

Given an absolute Unix-style path (always begins with '/'), return its
simplified canonical path.

'.' is the current directory, '..' is the parent directory, repeated '/'
counts as one, and names like '...' are ordinary directory names. The
canonical path starts with '/', joins directories with exactly one '/',
has no trailing '/' (unless it is root), and keeps no '.' or '..' segments.

Example 1:
  Input: path = "/home/"
  Output: "/home"

Example 2:
  Input: path = "/home//foo/"
  Output: "/home/foo"

Example 3:
  Input: path = "/home/user/Documents/../Pictures"
  Output: "/home/user/Pictures"

Constraints:
  1 <= path.length <= 3000
  path consists of English letters, digits, period '.', slash '/' or '_'.
  path is a valid absolute Unix path.
"""


class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        for path in path.split("/"):
            if path == "." or path == "":
                continue

            if path == "..":
                if stack:
                    stack.pop()
            
            else: stack.append(path)

        return "/" + "/".join(stack)
                


if __name__ == "__main__":
    sol = Solution()
    print(sol.simplifyPath("/home/"))                           # expected: /home
    print(sol.simplifyPath("/home//foo/"))                      # expected: /home/foo
    print(sol.simplifyPath("/home/user/Documents/../Pictures"))  # expected: /home/user/Pictures
    print(sol.simplifyPath("/../"))                             # expected: /
    print(sol.simplifyPath("/.../a/../b/c/../d/./"))            # expected: /.../b/d
