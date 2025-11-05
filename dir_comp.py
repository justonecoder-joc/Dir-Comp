#  - Construct base tree -> dictionary.
#  - Construct compare tree -> dictionary.
# 
#  - Traverse in compare tree.
#  	- Compare entry with base tree.
#  		- If exists in base tree: continue
#  		- Else: write base branch to base_file.txt
#  				write compare branch to compare_file.txt
# 
# 
# Approach 02:
#  - Construct base tree -> dictionary.
#  - Construct compare tree -> dictionary.
# 
#  - Get list of directories at root level. 
#  - 
#  - Traverse in compare tree.
#  	- Compare entry with base tree.
# 
#  	- If comparison fails.
#  		- 
#  		- If exists in base tree: continue
#  		- Else: write base branch to base_file.txt
#  				write compare branch to compare_file.txt

import os
import argparse


def combine(base_dirs, comp_dirs, debug=False, path='', write_file=None):
    combined_dirs = []
    diff_dirs_base = []
    diff_dirs_comp = []
    for directory in base_dirs:
        if directory not in comp_dirs:
            diff_dirs_base.append(path + '/' + directory)
        else:
            combined_dirs.append(directory)

    for directory in comp_dirs:
        if directory not in combined_dirs:
            diff_dirs_comp.append(path + '/' + directory)

    if (debug and write_file):
        write_file.write(f"Combined directories: {combined_dirs}\n")
        write_file.write(f"Base directories not in Compare: {diff_dirs_base}\n")
        write_file.write(f"Compare directories not in Base: {diff_dirs_comp}\n\n")
        # print("Combined directories", combined_dirs)
        # print("Base directories not in Compare:", diff_dirs_base)
        # print("Compare directories not in Base:", diff_dirs_comp)
        # print()

    return combined_dirs


def print_tree_dict(tree, prefix='', extensions=None):
    """
    Print the directory tree structure. Only include files matching the given extensions.
    """
    # Sort directory contents by name
    entries = sorted(tree.keys())
    # filtered_entries = [e for e in entries if os.path.isdir(os.path.join(directory, e)) or
    #                     any(e.endswith('.' + ext) for ext in extensions)] if extensions else entries
    
    for i, entry in enumerate(entries):
        n_tree = tree[entry]
        is_last = i == (len(entries) - 1)
        marker = '└── ' if is_last else '├── '
        print(prefix + marker + entry)
        if n_tree != None:
            extend_prefix = '    ' if is_last else '│   '
            print_tree_dict(n_tree, prefix=prefix+extend_prefix, extensions=extensions)


def dir_diff(base_tree, comp_tree, prefix='', path_prefix='', write_file=None):
    if base_tree != None and comp_tree != None:
        entries = sorted(combine(base_tree.keys(), comp_tree.keys(), debug=True, path=path_prefix, write_file=write_file))
    elif (write_file):
        entries = ''
        write_file.write("End\n")
        write_file.write(f"Remaining Base directories: {base_tree}\n")
        write_file.write(f"Remaining Compare directories: {comp_tree}\n")
        # print("End")
        # print("Remaining Base directories", base_tree)
        # print("Remaining Compare directories", comp_tree)
    
    for i, entry in enumerate(entries):
        n_tree_base = base_tree[entry]
        n_tree_comp = comp_tree[entry]
        is_last = i == (len(entries) - 1)
        marker = '└── ' if is_last else '├── '
        print(prefix + marker + entry)
        if n_tree_base != None or n_tree_comp != None:
            extend_prefix = '    ' if is_last else '│   '
            e_path_prefix = path_prefix + '/' + entry
            dir_diff(n_tree_base, n_tree_comp, prefix=prefix+extend_prefix, path_prefix=e_path_prefix, write_file=write_file)


def generate_dir_tree(directory, tree, prefix='', extensions=None):
    """
    Print the directory tree structure. Only include files matching the given extensions.
    """
    # Sort directory contents by name
    entries = sorted(os.listdir(directory))
    filtered_entries = [e for e in entries if os.path.isdir(os.path.join(directory, e)) or
                        any(e.endswith('.' + ext) for ext in extensions)] if extensions else entries
    
    for i, entry in enumerate(filtered_entries):
        tree[entry] = {}
        path = os.path.join(directory, entry)
        is_last = i == (len(filtered_entries) - 1)
        marker = '└── ' if is_last else '├── '
        print(prefix + marker + entry)
        if os.path.isdir(path):
            extend_prefix = '    ' if is_last else '│   '
            generate_dir_tree(path, tree[entry], prefix=prefix+extend_prefix, extensions=extensions)

if __name__ == "__main__":


    parser = argparse.ArgumentParser(description="Visualize directory structure with optional file extension filtering.")
    parser.add_argument('directory_base', nargs='?', default=os.getcwd(), help="Base directory to generate base tree from.")
    parser.add_argument('directory_comp', nargs='?', default=os.getcwd(), help="Compare directory to generate compare tree from.")
    parser.add_argument('-e', '--extensions', help="Comma-separated list of file extensions to include (e.g., tsx,ts,js).", default='')
    args = parser.parse_args()

    # Prepare extensions list
    extensions = args.extensions.split(',') if args.extensions else []

    # print(args.directory_base)
    # print(args.directory_comp)
    base_tree = {}
    comp_tree = {}
    generate_dir_tree(args.directory_base, base_tree, extensions=extensions)
    generate_dir_tree(args.directory_comp, comp_tree, extensions=extensions)

    write_file = open("dir_diff.txt", "w")
    # print(base_tree)
    # print()
    # print(comp_tree)

    write_file.write(str(base_tree))
    write_file.write("\n\n")
    write_file.write(str(comp_tree))
    write_file.write("\n\n")

    # base = {"folder_a" : {"folder_1" : {"folder_1_1" : {"folder_1_1_1" : None}}},
	# 		"folder_b" : {"folder_3" : {"folder_3_1" : None}, "folder_4" : None}}

    # compare = {"folder_a" : {"folder_1" : {"folder_1_1" : {"folder_1_1_1" : None}}, "folder_2" : None},
	# 		"folder_b" : {"folder_3" : None}}
	
	# # print("Base")
	# # print_tree_dict(base)
	# # print("\n\n")
	# # print("Compare")
	# # print_tree_dict(compare)
    dir_diff(base_tree, comp_tree, write_file=write_file)


    # # base_dirs = ["1", "2", "3", "4"]
    # # comp_dirs = ["2", "3", "4", "5", "6"]

    # # print(combine(base_dirs, comp_dirs))

    write_file.close()
