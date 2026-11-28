# AI_USE.md

One or two questions each. Everything else we wrote, ran and tested ourselves.

## Karim Abou Issa

**Tool used:** Claude, in the desktop app.

**What I asked:** why `float("nan")` is not equal to itself, and later whether `Product.sell` was safe
when an order had several lines.

**What came back:** a one-line explanation both times, and one tip - add repeated lines up before
checking stock instead of checking them one at a time.

**What I did myself:** the repository setup, the `Product` class, `sell()`, `sell_order`,
`top_sellers`, `save_data` / `load_data`, the input checks, the menu, the unit tests and the test
record, and the pseudocode and flowchart for `Product.sell`.

## Mohamad Khanafer

**Tool used:** Gemini.

**What I asked:** how to work out the units needed for the restock list.

**What came back:** an explanation; the `max(0, min_stock - quantity)` line is mine.

**What I did myself:** add and edit product, Find product, the minimum stock level and the restock
list, the Summary report, their unit tests, half of the test record, and the pseudocode and
flowchart for `add_product`.

## Other sources

- Python documentation, read in the browser: [json](https://docs.python.org/3/library/json.html),
  [unittest](https://docs.python.org/3/library/unittest.html),
  [float](https://docs.python.org/3/library/functions.html#float) - screenshot below

![the float page in the docs](docs/float.png)
