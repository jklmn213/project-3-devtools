from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

OUT = "assets/Project-3-DevTools-Documentation.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=9, leading=12))
styles.add(ParagraphStyle(name="Caption", parent=styles["BodyText"], fontSize=9, leading=11, textColor=colors.HexColor("#475569")))
styles.add(ParagraphStyle(name="CenterTitle", parent=styles["Title"], alignment=TA_CENTER, textColor=colors.HexColor("#1e3a5f")))

def box(label, height=1.35*inch):
    t = Table([[Paragraph(f"<b>{label}</b><br/><br/>Insert Chrome DevTools screenshot here", styles["Small"])]], colWidths=[6.65*inch], rowHeights=[height])
    t.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#94a3b8")),
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ]))
    return t

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.drawString(0.75*inch, 0.45*inch, "COMP 484 Project 3 - Chrome DevTools Part One")
    canvas.drawRightString(7.75*inch, 0.45*inch, f"Page {doc.page}")
    canvas.restoreState()

story = []
story += [Paragraph("Project 3: Chrome DevTools Part One", styles["CenterTitle"]),
          Spacer(1, 0.12*inch),
          Paragraph("Giga Pet debugging implementation and evidence guide", styles["Heading2"]),
          Paragraph("This document explains the DevTools demonstrations added to the separate Project 3 copy of Project 2. Replace each gray evidence box with the matching Chrome screenshot before submitting.", styles["BodyText"]),
          Spacer(1, 0.18*inch)]

summary = [
    [Paragraph("Requirement", styles["Small"]), Paragraph("Implementation", styles["Small"]), Paragraph("Evidence", styles["Small"])],
    ["Console logging", "runConsoleDemonstrations() in script.js", "Screenshots 01-03"],
    ["Browser diagnostics", "404, TypeError, and long-task controls", "Screenshots 04-06"],
    ["Filtering", "Console level, text, regex, source, and user filters", "Screenshots 07-11"],
    ["Sources debugging", "runDebugWorkflow() with temporary bug and fix", "Screenshots 12-15"],
]
tbl = Table(summary, colWidths=[1.45*inch, 3.2*inch, 2.0*inch])
tbl.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1e3a5f")),
    ("TEXTCOLOR", (0,0), (-1,0), colors.white),
    ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")),
    ("VALIGN", (0,0), (-1,-1), "TOP"),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,-1), 9),
    ("LEADING", (0,0), (-1,-1), 11),
    ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
]))
story += [tbl, PageBreak()]

story += [Paragraph("1. Console Message Logging", styles["Heading1"]),
          Paragraph("Click Run console demonstrations. The function produces info and log messages, a warning, an error, a structured table, a grouped set of values, and a CSS-styled custom message using %c.", styles["BodyText"]), Spacer(1, 0.12*inch),
          box("Screenshot 01 - All console methods visible"), Spacer(1, 0.12*inch),
          box("Screenshot 02 - Expanded console.table() and console.group()", 1.2*inch), Spacer(1, 0.12*inch),
          box("Screenshot 03 - Custom %c styled output", 1.2*inch), PageBreak()]

story += [Paragraph("2. Browser-Logged Messages", styles["Heading1"]),
          Paragraph("The 404 control requests a file that does not exist. The TypeError control accesses name on null. The violation control performs busy work in a click handler long enough for Chrome to report a long-task warning in many versions.", styles["BodyText"]), Spacer(1, 0.12*inch),
          box("Screenshot 04 - Network panel with 404 request"), Spacer(1, 0.12*inch),
          box("Screenshot 05 - Console TypeError", 1.2*inch), Spacer(1, 0.12*inch),
          box("Screenshot 06 - Console [Violation] warning", 1.2*inch), PageBreak()]

story += [Paragraph("3. Filtering Console Messages", styles["Heading1"]),
          Paragraph("Use the Console filter controls after generating the messages. Capture each filter with its selected control and the resulting messages visible. Use a keyword such as Buddy for text filtering and /Info|Warning|Error/ for regular-expression filtering.", styles["BodyText"]), Spacer(1, 0.12*inch),
          box("Screenshot 07 - Filter by log level", 1.05*inch), Spacer(1, 0.08*inch),
          box("Screenshot 08 - Filter by text keyword", 1.05*inch), Spacer(1, 0.08*inch),
          box("Screenshot 09 - Filter by regular expression", 1.05*inch), Spacer(1, 0.08*inch),
          box("Screenshot 10 - Filter by message source", 1.05*inch), Spacer(1, 0.08*inch),
          box("Screenshot 11 - User messages filter", 1.05*inch), PageBreak()]

story += [Paragraph("4. JavaScript Debugging Workflow", styles["Heading1"]),
          Paragraph("The debugging example calculates projected energy. To demonstrate the bug, temporarily change the projectedEnergy line to energyBefore + undefined. Set a breakpoint on that line, reload, and click Run debugging example. Inspect energyBefore, exerciseCost, and projectedEnergy in Scope, Watch, and the Console drawer. Restore the subtraction line and verify the corrected result.", styles["BodyText"]), Spacer(1, 0.12*inch),
          box("Screenshot 12 - Incorrect behavior reproduced", 1.1*inch), Spacer(1, 0.08*inch),
          box("Screenshot 13 - Sources panel line breakpoint", 1.1*inch), Spacer(1, 0.08*inch),
          box("Screenshot 14 - Paused Scope, Watch, and Console drawer", 1.1*inch), Spacer(1, 0.08*inch),
          box("Screenshot 15 - Fixed code and verified result", 1.1*inch), PageBreak()]

story += [Paragraph("Submission Checklist", styles["Heading1"]),
          Paragraph("Before submitting the GitHub Pages URL, confirm the original Project 2 repository is unchanged, the new repository contains the updated script and README, the completed PDF is inside assets/, all screenshot files are inside screenshots/, and the final debugging code uses the corrected subtraction line.", styles["BodyText"]), Spacer(1, 0.15*inch)]
checks = [["[ ]", "New repository created from Project 2"], ["[ ]", "All required controls work"], ["[ ]", "15 labeled DevTools screenshots inserted"], ["[ ]", "PDF saved in assets/"], ["[ ]", "GitHub Pages URL tested in an incognito window"], ["[ ]", "Canvas submission uses the new repository URL"]]
ct = Table(checks, colWidths=[0.4*inch, 6.25*inch])
ct.setStyle(TableStyle([("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#cbd5e1")), ("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("FONTSIZE", (0,0), (-1,-1), 10), ("ROWBACKGROUNDS", (0,0), (-1,-1), [colors.white, colors.HexColor("#f8fafc")])]))
story.append(ct)

doc = SimpleDocTemplate(OUT, pagesize=letter, rightMargin=0.75*inch, leftMargin=0.75*inch, topMargin=0.65*inch, bottomMargin=0.7*inch, title="Project 3 Chrome DevTools Documentation")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
