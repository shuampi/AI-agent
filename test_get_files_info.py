from functions.get_files_info import get_files_info

a= get_files_info("calculator", ".")
b = get_files_info("calculator", "pkg")
c = get_files_info("calculator", "/bin")
d = get_files_info("calculator", "../")

print(f"Result for current directory:\n{a}")
print(f"Result for 'pkg' directory:\n{b}")
print(f"Result for '/bin' directory:\n{c}")
print(f"Result for '../' directory:\n{d}")