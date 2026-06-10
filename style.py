import qdarkstyle


from variables import (
    DARKER_PRIMARY_COLOR,
    DARKEST_PRIMARY_COLOR,
    PRIMARY_COLOR
)

qss = f"""
QPushButton[cssClass="specialButton"] {{
    color: #fff;
    background: {PRIMARY_COLOR};
}}
QPushButton[cssClass="specialButton"]:hover {{
    color: #fff;
    background: {DARKER_PRIMARY_COLOR};
}}
QPushButton[cssClass="specialButton"]:pressed {{
    color: #fff;
    background: {DARKEST_PRIMARY_COLOR};
}}
"""

def setupTheme(app):
    # Aplica o tema escuro do qdarkstyle
    app.setStyleSheet(qdarkstyle.load_stylesheet())

    # Aplica seu QSS customizado
    app.setStyleSheet(app.styleSheet() + qss)


    