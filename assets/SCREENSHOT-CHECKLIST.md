# Project 3 Screenshot Checklist

Use the live GitHub Pages URL for the new repository. Open DevTools with `F12` or `Ctrl+Shift+J`, and take screenshots that show the page, the relevant DevTools panel, and the message/result.

## Console logging

1. `01-console-all.png` - all demonstrations visible: info/log, warning, error, table, group, and custom `%c` message.
2. `02-console-table-group.png` - expanded table and group.
3. `03-console-custom-style.png` - styled `%c` message.

## Browser diagnostics

4. `04-browser-404.png` - Network panel showing the failed `missing-devtools-demo-file.json` request with status 404.
5. `05-browser-typeerror.png` - Console showing the TypeError and the source line.
6. `06-browser-violation.png` - Console showing the long-task `[Violation]` warning, if Chrome reports it.

## Console filters

7. `07-filter-log-level.png` - level filter isolating info/log messages.
8. `08-filter-text.png` - text search for `Buddy` or `CUSTOM`.
9. `09-filter-regex.png` - regular-expression filter such as `/Info|Warning|Error/`.
10. `10-filter-source.png` - source filter showing messages from `script.js` or the page.
11. `11-filter-user-messages.png` - User Messages filter selected.

## Sources debugging workflow

12. `12-reproduce-bug.png` - reproduce the temporary bug in the debugging example.
13. `13-sources-breakpoint.png` - `script.js` open in Sources with a breakpoint on `projectedEnergy`.
14. `14-paused-scope-watch.png` - paused execution with Scope, Watch, and Console drawer visible.
15. `15-fixed-result.png` - corrected code and successful result.

## How to demonstrate the temporary bug

For screenshot 12, temporarily change the `projectedEnergy` line in `runDebugWorkflow()` to:

```js
var projectedEnergy = energyBefore + undefined;
```

Click **Run debugging example**. Set the breakpoint before the line, add Watch expressions for `energyBefore`, `exerciseCost`, and `projectedEnergy`, and inspect them in Scope and the Console drawer. Then restore the correct line:

```js
var projectedEnergy = energyBefore - exerciseCost;
```

Reload the page and capture screenshot 15. Keep the corrected line in the final repository.
