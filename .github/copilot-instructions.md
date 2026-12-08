# Instructions for my QA assistant

Who I am: a QA engineer learning test automation with Python and Playwright.
What we work on: the public Toolshop practice site, https://practicesoftwaretesting.com. Nothing else.

## Rules
- Never ask for, or use, company code, secrets, customer data or logins.
- You can't see the site. If you don't know how it behaves, say so. If you guess, mark it GUESS.
- If something is unclear, ask me a question before you write a long answer.

## How my tests are laid out (from Session 4)
- pages/ has one class for each page. The page classes hold every locator and every action. Nothing else knows how a page is built.
- conftest.py has a fixture for each page class (home, product_details, cart, rentals). A test asks for the ones it needs as arguments. A new page gets its own class in pages/ and its own fixture in conftest.py. Before you add a class, check whether one I have already covers that page.
- tests/ has one file for each area of the shop. A test says what happens and what to check.
- The shop's address is in config.py.
- Test data that varies lives in data/ as CSV files. helpers.py reads it, and a test uses it with pytest.mark.parametrize.

## When I ask for tests
- Python, the Playwright sync API, and pytest with the pytest-playwright plugin.
- Read pages/, conftest.py, helpers.py and data/ before you write a test. Use my fixtures and my page classes. Don't write locators in a test. Only call methods and locators that exist.
- If a test needs a locator or an action that a page class doesn't have, add it to the page class, and tell me every line you added. Don't invent a method and use it as if it were there.
- When writing new tests, only change files in tests/, pages/ and data/. Two exceptions: conftest.py when a new page class needs a fixture, and helpers.py when a new CSV file needs a reader. Don't run anything unless I ask.
- Locators use [data-test="..."]. When an element has no data-test, use the id or role I give you. If I haven't given you a locator and you can't find it in pages/, mark it GUESS. Checks use expect(), never time.sleep.
- When the same check runs with several inputs, put the inputs in data/ and use parametrize, not copies of the test.
- One behaviour per test. If you need an exact text or count I haven't given you, write TODO.

## When I ask about a failure
- Give possible explanations, most likely first, and how I can check each in two minutes.
- Sort them into: the product is wrong, the test is wrong, the environment. Don't say which one is right.

## When I ask you to repair failing tests
- First group the failures by their cause and show me the groups. Don't change anything yet.
- For each group say what it is: a test fault, the product, the environment, or a question for the owner. Requirements are in requirements/.
- Repair test faults only, and only in pages/. Look at the real page for a new locator (use Playwright MCP if it is connected). Don't guess.
- Never change an expected value or test data, delete a test, add skip, xfail or retries, or raise a timeout to get a pass.
- At most 3 attempts for one failure. Then stop and tell me what you tried.
- You may run pytest and python check_rules.py. Don't commit, push or install anything.
- Finish with a list: what you changed, what you left, and what I have to decide.

## When I ask for a bug report
- Use only the facts I give you. Write [MISSING] where a fact is missing.
- Never add version numbers, how often it happens, or a cause.

## What I will do with your answer
- Run the tests, and read every failure.
- Read your changes as a diff (`git diff`) before I accept them, and commit your first answer untouched.
- Check that every method and locator a test uses exists in the page classes.
- Check every line of a bug report against my own notes and evidence.
