The three of us used a chatbot a few times - questions, and a starting point for a couple of functions.

## Karim Abou Issa

**Tool used:** Claude, in the desktop app.

**What I asked:** how to keep `to_dict` and `from_dict` in step, and whether a blank name in the saved file should be allowed.

**What came back:** an explanation, and a nudge to raise on a damaged record instead of loading it half-built.

**What I did myself:** the repository setup, the `Product` fields and `stock_value`, `to_dict` / `from_dict`, `find_by_id`, `read_int` / `read_text`, the print helpers, four of the manual tests, the unit tests and the test plan, and the pseudocode and flowchart for `from_dict`.

## Mohamad Khanafer

**Tool used:** Gemini.

**What I asked:** how to work out the units needed for the restock list.

**What came back:** an explanation, which I used to write `units_needed`.

**What I did myself:** everything else on my side - add and edit product, Find product, the minimum stock level and the restock list, the Summary report, their unit tests, half of the test record, and the pseudocode and flowchart for `add_product`.

## Ali Mohamad Dirani

**Tool used:** a chatbot, twice, on my phone.

**What I asked:** how `json.dump` handles a list of dicts, whether `sort` keeps ties in order, and why `float("nan")` is not equal to itself.

**What came back:** an explanation each time.

**What I did myself:** `Product.sell` and `sell_order`, `save_data` / `load_data`, `top_sellers`, `read_float`, the order and file menu options and the menu loop, with their tests.

## Other sources

- Python documentation, read in the browser: [json](https://docs.python.org/3/library/json.html), [unittest](https://docs.python.org/3/library/unittest.html), [float](https://docs.python.org/3/library/functions.html#float) - screenshot below

![the float page in the docs](docs/float.png)
