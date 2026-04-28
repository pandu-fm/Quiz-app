from django.core.management.base import BaseCommand
from api.models import Level, ShortcutSheet

WORD_SHORTCUTS = [
    {
        "category": "Frequently Used",
        "shortcuts": [
            {"keys": "Ctrl+C",         "description": "Copy selected content to Clipboard"},
            {"keys": "Ctrl+X",         "description": "Cut selected content to Clipboard"},
            {"keys": "Ctrl+V",         "description": "Paste content from Clipboard"},
            {"keys": "Ctrl+Z",         "description": "Undo the last action"},
            {"keys": "Ctrl+Y",         "description": "Redo or repeat the last action"},
            {"keys": "Ctrl+S",         "description": "Save the document"},
            {"keys": "Ctrl+P",         "description": "Print the document"},
            {"keys": "Ctrl+N",         "description": "Create a new document"},
            {"keys": "Ctrl+O",         "description": "Open a document"},
            {"keys": "Ctrl+W",         "description": "Close the document"},
            {"keys": "Ctrl+A",         "description": "Select all document content"},
            {"keys": "Ctrl+F",         "description": "Find text in the document"},
            {"keys": "Ctrl+H",         "description": "Find and replace text"},
            {"keys": "Ctrl+G",         "description": "Go to a specific page, bookmark, or location"},
            {"keys": "F12",            "description": "Save As (open Save As dialog)"},
            {"keys": "Alt+F4",         "description": "Quit Word"},
        ]
    },
    {
        "category": "Character Formatting",
        "shortcuts": [
            {"keys": "Ctrl+B",           "description": "Apply or remove bold formatting"},
            {"keys": "Ctrl+I",           "description": "Apply or remove italic formatting"},
            {"keys": "Ctrl+U",           "description": "Apply or remove underline"},
            {"keys": "Ctrl+Shift+W",     "description": "Underline words but not spaces"},
            {"keys": "Ctrl+Shift+D",     "description": "Double-underline text"},
            {"keys": "Ctrl+Shift+K",     "description": "Format letters as small capitals"},
            {"keys": "Ctrl+Shift+A",     "description": "Format letters as all capitals"},
            {"keys": "Ctrl+=",           "description": "Apply subscript formatting"},
            {"keys": "Ctrl+Shift+=",     "description": "Apply superscript formatting"},
            {"keys": "Ctrl+D",           "description": "Open the Font dialog box"},
            {"keys": "Ctrl+Shift+F",     "description": "Activate the Font Name box in toolbar"},
            {"keys": "Ctrl+Shift+P",     "description": "Activate the Font Size box in toolbar"},
            {"keys": "Ctrl+]",           "description": "Increase font size by 1 point"},
            {"keys": "Ctrl+[",           "description": "Decrease font size by 1 point"},
            {"keys": "Ctrl+Shift+>",     "description": "Increase font size"},
            {"keys": "Ctrl+Shift+<",     "description": "Decrease font size"},
            {"keys": "Ctrl+Spacebar",    "description": "Remove manual character formatting"},
            {"keys": "Shift+F3",         "description": "Change case of letters (cycle)"},
        ]
    },
    {
        "category": "Paragraph Formatting",
        "shortcuts": [
            {"keys": "Ctrl+E",         "description": "Center the paragraph"},
            {"keys": "Ctrl+L",         "description": "Left-align the paragraph"},
            {"keys": "Ctrl+R",         "description": "Right-align the paragraph"},
            {"keys": "Ctrl+J",         "description": "Justify the paragraph"},
            {"keys": "Ctrl+1",         "description": "Set single-line spacing"},
            {"keys": "Ctrl+2",         "description": "Set double-line spacing"},
            {"keys": "Ctrl+5",         "description": "Set 1.5-line spacing"},
            {"keys": "Ctrl+0",         "description": "Add or remove 6pt space before paragraph"},
            {"keys": "Ctrl+M",         "description": "Indent paragraph from left"},
            {"keys": "Ctrl+Shift+M",   "description": "Remove paragraph indent from left"},
            {"keys": "Ctrl+T",         "description": "Create a hanging indent"},
            {"keys": "Ctrl+Shift+T",   "description": "Reduce a hanging indent"},
            {"keys": "Ctrl+Q",         "description": "Remove paragraph formatting"},
        ]
    },
    {
        "category": "Styles",
        "shortcuts": [
            {"keys": "Ctrl+Shift+N",   "description": "Apply Normal style"},
            {"keys": "Ctrl+Alt+1",     "description": "Apply Heading 1 style"},
            {"keys": "Ctrl+Alt+2",     "description": "Apply Heading 2 style"},
            {"keys": "Ctrl+Alt+3",     "description": "Apply Heading 3 style"},
            {"keys": "Ctrl+Shift+L",   "description": "Apply List Bullet style"},
            {"keys": "Alt+Ctrl+K",     "description": "Start AutoFormat"},
        ]
    },
    {
        "category": "Navigation",
        "shortcuts": [
            {"keys": "Ctrl+Home",        "description": "Move to the beginning of the document"},
            {"keys": "Ctrl+End",         "description": "Move to the end of the document"},
            {"keys": "Home",             "description": "Move to the beginning of the line"},
            {"keys": "End",              "description": "Move to the end of the line"},
            {"keys": "Ctrl+Right Arrow", "description": "Move one word to the right"},
            {"keys": "Ctrl+Left Arrow",  "description": "Move one word to the left"},
            {"keys": "Ctrl+Down Arrow",  "description": "Move to the next paragraph"},
            {"keys": "Ctrl+Up Arrow",    "description": "Move to the previous paragraph"},
            {"keys": "Ctrl+Page Down",   "description": "Move to the top of the next page"},
            {"keys": "Ctrl+Page Up",     "description": "Move to the top of the previous page"},
            {"keys": "Page Down",        "description": "Move one screen down"},
            {"keys": "Page Up",          "description": "Move one screen up"},
            {"keys": "F5",               "description": "Open Go To dialog (navigate to page/section)"},
        ]
    },
    {
        "category": "Text Selection",
        "shortcuts": [
            {"keys": "Shift+Right Arrow",       "description": "Select one character to the right"},
            {"keys": "Shift+Left Arrow",        "description": "Select one character to the left"},
            {"keys": "Ctrl+Shift+Right Arrow",  "description": "Select to the end of a word"},
            {"keys": "Ctrl+Shift+Left Arrow",   "description": "Select to the beginning of a word"},
            {"keys": "Shift+End",               "description": "Select to the end of a line"},
            {"keys": "Shift+Home",              "description": "Select to the beginning of a line"},
            {"keys": "Shift+Down Arrow",        "description": "Select one line down"},
            {"keys": "Shift+Up Arrow",          "description": "Select one line up"},
            {"keys": "Ctrl+Shift+End",          "description": "Select to the end of the document"},
            {"keys": "Ctrl+Shift+Home",         "description": "Select to the beginning of the document"},
            {"keys": "Shift+Page Down",         "description": "Select one screen down"},
            {"keys": "Shift+Page Up",           "description": "Select one screen up"},
            {"keys": "Ctrl+A",                  "description": "Select the entire document"},
            {"keys": "F8",                      "description": "Extend selection (press again to extend further)"},
            {"keys": "Ctrl+Shift+F8+Arrow",     "description": "Select a vertical block of text"},
        ]
    },
    {
        "category": "Tables",
        "shortcuts": [
            {"keys": "Tab",              "description": "Move to the next cell; insert new row at last cell"},
            {"keys": "Shift+Tab",        "description": "Move to the previous cell"},
            {"keys": "Alt+Home",         "description": "Move to the first cell in a row"},
            {"keys": "Alt+End",          "description": "Move to the last cell in a row"},
            {"keys": "Alt+Page Up",      "description": "Move to the first cell in a column"},
            {"keys": "Alt+Page Down",    "description": "Move to the last cell in a column"},
            {"keys": "Alt+Shift+Up",     "description": "Move a row up"},
            {"keys": "Alt+Shift+Down",   "description": "Move a row down"},
            {"keys": "Ctrl+Tab",         "description": "Insert a tab character in a cell"},
            {"keys": "Enter",            "description": "Start a new paragraph in a cell"},
        ]
    },
    {
        "category": "Editing & Deletion",
        "shortcuts": [
            {"keys": "Backspace",          "description": "Delete one character to the left"},
            {"keys": "Delete",             "description": "Delete one character to the right"},
            {"keys": "Ctrl+Backspace",     "description": "Delete one word to the left"},
            {"keys": "Ctrl+Delete",        "description": "Delete one word to the right"},
            {"keys": "Ctrl+K",             "description": "Insert a hyperlink"},
            {"keys": "Enter",              "description": "Insert a paragraph break"},
            {"keys": "Shift+Enter",        "description": "Insert a line break (soft return)"},
            {"keys": "Ctrl+Enter",         "description": "Insert a page break"},
            {"keys": "Ctrl+Shift+Enter",   "description": "Insert a column break"},
            {"keys": "Ctrl+Shift+Spacebar","description": "Insert a non-breaking space"},
            {"keys": "Ctrl+Hyphen",        "description": "Insert an optional hyphen"},
            {"keys": "Ctrl+Shift+Hyphen",  "description": "Insert a non-breaking hyphen"},
            {"keys": "Alt+Ctrl+C",         "description": "Insert copyright symbol ©"},
            {"keys": "Alt+Ctrl+R",         "description": "Insert registered trademark symbol ®"},
            {"keys": "Alt+Ctrl+T",         "description": "Insert trademark symbol ™"},
            {"keys": "Alt+Ctrl+.",         "description": "Insert ellipsis (…)"},
        ]
    },
    {
        "category": "Views & Windows",
        "shortcuts": [
            {"keys": "Ctrl+F2",       "description": "Print Preview"},
            {"keys": "Alt+Ctrl+P",    "description": "Switch to Print Layout view"},
            {"keys": "Alt+Ctrl+O",    "description": "Switch to Outline view"},
            {"keys": "Alt+Ctrl+N",    "description": "Switch to Draft view"},
            {"keys": "Ctrl+F1",       "description": "Show or hide the ribbon"},
            {"keys": "Ctrl+Alt+S",    "description": "Split the document window"},
            {"keys": "Ctrl+F6",       "description": "Switch to the next open document window"},
            {"keys": "Alt+F5",        "description": "Restore the program window size"},
        ]
    },
    {
        "category": "Review & Proofing",
        "shortcuts": [
            {"keys": "F7",            "description": "Open Spelling & Grammar check"},
            {"keys": "Shift+F7",      "description": "Open Thesaurus"},
            {"keys": "Alt+F7",        "description": "Find next spelling or grammar error"},
            {"keys": "Ctrl+Shift+E",  "description": "Turn Track Changes on or off"},
            {"keys": "Alt+Shift+C",   "description": "Accept tracked change"},
        ]
    },
    {
        "category": "Fields & References",
        "shortcuts": [
            {"keys": "Alt+Shift+D",   "description": "Insert DATE field"},
            {"keys": "Alt+Shift+T",   "description": "Insert TIME field"},
            {"keys": "Alt+Shift+P",   "description": "Insert PAGE field"},
            {"keys": "Ctrl+F9",       "description": "Insert an empty field { }"},
            {"keys": "F9",            "description": "Update selected fields"},
            {"keys": "Shift+F9",      "description": "Toggle field code/result display"},
            {"keys": "Alt+F9",        "description": "Toggle all field codes display"},
            {"keys": "Ctrl+Shift+F9", "description": "Unlink (lock) a field"},
            {"keys": "Alt+Shift+F9",  "description": "Run GOTOBUTTON or MACROBUTTON from field"},
        ]
    },
    {
        "category": "Mail Merge",
        "shortcuts": [
            {"keys": "Alt+Shift+K",   "description": "Preview a mail merge"},
            {"keys": "Alt+Shift+N",   "description": "Merge a document"},
            {"keys": "Alt+Shift+M",   "description": "Print the merged document"},
            {"keys": "Alt+Shift+E",   "description": "Edit a mail-merge data document"},
            {"keys": "Alt+Shift+F",   "description": "Insert a merge field"},
        ]
    },
]


class Command(BaseCommand):
    help = 'Seeds Word keyboard shortcuts (linked to Word Processing levels if they exist)'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding Word shortcuts...')

        # Try to link to a Word Processing / Computer Operator level
        level = None
        from api.models import Level
        level_qs = Level.objects.filter(
            name__icontains='word'
        ).first() or Level.objects.filter(
            faculty__name__icontains='computer'
        ).first()
        level = level_qs

        sheet, created = ShortcutSheet.objects.update_or_create(
            title='Microsoft Word Keyboard Shortcuts',
            defaults={
                'level': level,
                'source_url': 'https://support.microsoft.com/en-us/office/keyboard-shortcuts-in-word-95ef89dd-7142-4b50-afb2-f762f663ceb2',
                'data': WORD_SHORTCUTS,
            }
        )

        action = 'Created' if created else 'Updated'
        linked = f' (linked to level: {level})' if level else ' (no level linked — attach via Admin)'
        self.stdout.write(self.style.SUCCESS(f'{action} sheet "{sheet.title}"{linked}'))
        self.stdout.write(self.style.SUCCESS(
            f'Total categories: {len(WORD_SHORTCUTS)}, '
            f'Total shortcuts: {sum(len(c["shortcuts"]) for c in WORD_SHORTCUTS)}'
        ))
