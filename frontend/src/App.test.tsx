import { renderToStaticMarkup } from "react-dom/server";
import { expect, test } from "vitest";
import { App } from "./App";

test("AC-3 AC-7 root renders no screen", () => {
	expect(renderToStaticMarkup(<App />)).toBe("");
});
