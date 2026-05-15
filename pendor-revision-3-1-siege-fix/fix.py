# a script I used to revert Pendor tweak 9g (https://pop3.fandom.com/wiki/Tweaks#Tweak_9_g) in Pendor Revision 3.1
# I haven't exhaustively tested the resulting mission_templates.txt, so I make no guarantees about its efficacy
# use at your own risk, and make sure to keep backups of the module .txt files you replace.

VANILLA_STRING = "33 3 1224979098644774914 1 3"
PATCH_STRING = "30 2 1224979098644774914 1"


def read_postpatch_file() -> list[str]:
    with open('mission_templates_postpatch.txt', 'r', encoding='utf-8') as infile:
        content = infile.read()
        return content.split('\n')
        
        
def read_vanilla_file() -> list[str]:
    with open('mission_templates_vanilla.txt', 'r', encoding='utf-8') as infile:
        content = infile.read()
        return content.split('\n')


def main():
    postpatch_lines = read_postpatch_file()
    vanilla_lines = read_vanilla_file()
    
    match_lines = [(i, e) for (i, e) in enumerate(postpatch_lines) if PATCH_STRING in e]
    # each line with a match may contain between 1 and 3 occurrences of the patched string

    assert (len([e for e in vanilla_lines if (VANILLA_STRING in e and PATCH_STRING in e)]) == 0)
    # there are no lines in the vanilla file which contain both the vanilla string and the patch string
    # so, if we need to replace any occurrences in a line, we should need to replace ALL occurrences
    
    revert_count = 0
    for (idx, line) in match_lines:
        match_count = line.count(PATCH_STRING)
        
        reverted_line = line.replace(PATCH_STRING, VANILLA_STRING)
        if (reverted_line in vanilla_lines):
            # this line was in the vanilla file; commit to the revert
            postpatch_lines[idx] = reverted_line
            revert_count += match_count

    # postpatch_lines is now in the pre-fix state we wanted to revert to
    
    # make sure we reverted the number of occurrences that we expected
    assert (revert_count == 92)
    
    # ensure there are still 10 occurrences of the patch string, as we expect
    assert (sum([e.count(PATCH_STRING) for e in postpatch_lines if PATCH_STRING in e]) == 10)
    
    # write the fixed content to disk
    with open('FIXED_mission_templates.txt', 'w') as outfile:
        outfile.writelines(f"{line}\n" for line in postpatch_lines[:-1])
        # we slice off the last element to avoid adding an extra empty line to the end of the file
    
    
if __name__ == "__main__":
    main()
