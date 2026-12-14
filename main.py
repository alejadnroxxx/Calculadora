
import ast
import operator

from kivy.core.window import Window
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.utils import platform

from kivymd.app import MDApp
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDIcon
from kivymd.uix.button import MDIconButton


# --------------------------------------------------
# CONFIGURACIÓN DE VENTANA
# --------------------------------------------------

if platform in ("win", "linux", "macosx"):
    Window.size = (400, 720)


# --------------------------------------------------
# EVALUACIÓN SEGURA
# --------------------------------------------------

OPERADORES_AST = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def evaluar(expresion):

    if len(expresion) > 200:
        raise ValueError("Expresión demasiado larga")

    def _eval(nodo):

        if isinstance(nodo, ast.Expression):
            return _eval(nodo.body)

        if isinstance(nodo, ast.Constant) and type(nodo.value) in (int, float):
            return nodo.value

        if isinstance(nodo, ast.BinOp) and type(nodo.op) in OPERADORES_AST:
            return OPERADORES_AST[type(nodo.op)](
                _eval(nodo.left),
                _eval(nodo.right)
            )

        if isinstance(nodo, ast.UnaryOp) and type(nodo.op) in OPERADORES_AST:
            return OPERADORES_AST[type(nodo.op)](
                _eval(nodo.operand)
            )

        raise ValueError("Expresión no válida")

    return _eval(ast.parse(expresion, mode="eval"))


def normalizar(expresion):

    return (
        expresion
        .replace("×", "*")
        .replace("÷", "/")
        .replace("−", "-")
    )


def formatear(valor):

    return f"{valor:.10g}"


# --------------------------------------------------
# COLORES
# --------------------------------------------------

TEXTO = (0.07, 0.07, 0.07, 1)
TEXTO_SUAVE = (0.50, 0.50, 0.52, 1)
ACENTO = (0.07, 0.07, 0.07, 1)
BLANCO = (1, 1, 1, 1)


ESTILOS = {

    "num": (BLANCO, TEXTO),

    "func": (
        (0.84, 0.84, 0.86, 1),
        TEXTO
    ),

    "clear": (
        (0.68, 0.68, 0.70, 1),
        TEXTO
    ),

    "op": (
        (0.24, 0.24, 0.26, 1),
        BLANCO
    ),

    "igual": (
        (0.07, 0.07, 0.07, 1),
        BLANCO
    ),

}


TECLAS = [

    ("C", "clear"),
    ("(", "func"),
    (")", "func"),
    ("÷", "op"),

    ("7", "num"),
    ("8", "num"),
    ("9", "num"),
    ("×", "op"),

    ("4", "num"),
    ("5", "num"),
    ("6", "num"),
    ("−", "op"),

    ("1", "num"),
    ("2", "num"),
    ("3", "num"),
    ("+", "op"),

    ("⌫", "func"),
    ("0", "num"),
    (".", "num"),
    ("=", "igual"),

]


OPERADORES = ("÷", "×", "−", "+")


# --------------------------------------------------
# INTERFAZ KV
# --------------------------------------------------

KV = """

MDScreenManager:

    # ==============================================
    # PANTALLA PRINCIPAL
    # ==============================================

    MDScreen:
        name: "calc"
        md_bg_color: 0.93, 0.93, 0.94, 1

        MDBoxLayout:
            orientation: "vertical"

            # BARRA SUPERIOR

            MDBoxLayout:
                orientation: "horizontal"
                size_hint_y: None
                height: "60dp"
                padding: "12dp"
                spacing: "10dp"

                Label:
                    text: "Calculadora"
                    color: 0.07, 0.07, 0.07, 1
                    font_size: "22sp"
                    bold: True
                    halign: "left"
                    valign: "middle"
                    text_size: self.size

                Widget:

                MDIconButton:
                    icon: "history"
                    user_font_size: "30sp"
                    theme_text_color: "Custom"
                    text_color: 0.07, 0.07, 0.07, 1
                    size_hint: None, None
                    size: "48dp", "48dp"
                    on_release: app.mostrar_historial()

            # PANTALLA DE RESULTADOS

            MDBoxLayout:
                size_hint_y: 0.30
                padding: "14dp", "0dp", "14dp", "6dp"

                MDCard:
                    orientation: "vertical"
                    md_bg_color: 1, 1, 1, 1
                    radius: [dp(28)]
                    elevation: 0
                    padding: "20dp", "12dp", "20dp", "12dp"

                    Label:
                        id: expresion
                        text: ""
                        font_size: "48sp"
                        color: 0.07, 0.07, 0.07, 1
                        halign: "right"
                        valign: "bottom"
                        text_size: self.size
                        shorten: True
                        shorten_from: "left"

                    Label:
                        id: vista_previa
                        text: ""
                        font_size: "24sp"
                        color: 0.45, 0.45, 0.47, 1
                        halign: "right"
                        valign: "middle"
                        text_size: self.size
                        size_hint_y: None
                        height: "36dp"

            # TECLADO

            MDGridLayout:
                id: teclado
                cols: 4
                spacing: "10dp"
                padding: "14dp"
                size_hint_y: 0.70


    # ==============================================
    # PANTALLA HISTORIAL
    # ==============================================

    MDScreen:
        name: "historial"
        md_bg_color: 0.93, 0.93, 0.94, 1

        MDBoxLayout:
            orientation: "vertical"

            # BARRA DEL HISTORIAL

            MDBoxLayout:
                orientation: "horizontal"
                size_hint_y: None
                height: "60dp"
                padding: "10dp"
                spacing: "8dp"

                Button:
                    text: "Volver"
                    size_hint_x: None
                    width: "85dp"
                    background_normal: ""
                    background_color: 0.25, 0.25, 0.25, 1
                    color: 1, 1, 1, 1
                    on_release: app.volver()

                Label:
                    text: "Historial"
                    color: 0.07, 0.07, 0.07, 1
                    font_size: "21sp"
                    bold: True

                Button:
                    text: "Borrar"
                    size_hint_x: None
                    width: "85dp"
                    background_normal: ""
                    background_color: 0.25, 0.25, 0.25, 1
                    color: 1, 1, 1, 1
                    on_release: app.borrar_historial()

            Label:
                text: "Toca una operación para usar su resultado"
                font_size: "14sp"
                color: 0.50, 0.50, 0.52, 1
                halign: "left"
                valign: "middle"
                text_size: self.size
                padding_x: "20dp"
                size_hint_y: None
                height: "40dp"

            # LISTA DESPLAZABLE

            FloatLayout:

                ScrollView:
                    do_scroll_x: False
                    do_scroll_y: True

                    MDBoxLayout:
                        id: lista_historial
                        orientation: "vertical"
                        size_hint_y: None
                        height: self.minimum_height
                        spacing: "10dp"
                        padding: "14dp"

                Label:
                    id: vacio
                    text: "Aún no hay operaciones"
                    font_size: "18sp"
                    color: 0.50, 0.50, 0.52, 1
                    size_hint: None, None
                    size: self.texture_size
                    pos_hint: {"center_x": .5, "center_y": .5}

"""


# --------------------------------------------------
# ETIQUETAS DEL HISTORIAL
# --------------------------------------------------

def crear_etiqueta(texto, tamano, color, negrita=False):

    etiqueta = Label(
        text=texto,
        font_size=tamano,
        color=color,
        bold=negrita,
        halign="left",
        valign="middle",
        shorten=True,
        shorten_from="right",
    )

    etiqueta.bind(
        size=lambda inst, val: setattr(
            inst, "text_size", val
        )
    )

    return etiqueta


# --------------------------------------------------
# APLICACIÓN PRINCIPAL
# --------------------------------------------------

class Calculadora(MDApp):

    def build(self):

        self.theme_cls.theme_style = "Light"
        self.theme_cls.primary_palette = "Gray"

        self.historial = []
        self.recien_calculado = False

        return Builder.load_string(KV)


    # ==============================================
    # INICIAR
    # ==============================================

    def on_start(self):

        teclado = self.root.ids.teclado

        for texto, tipo in TECLAS:

            teclado.add_widget(
                self.crear_tecla(texto, tipo)
            )


    # ==============================================
    # CREAR TECLAS
    # ==============================================

    def crear_tecla(self, texto, tipo):

        fondo, color_texto = ESTILOS[tipo]

        tarjeta = MDCard(
            md_bg_color=fondo,
            radius=[dp(26)],
            elevation=0,
            ripple_behavior=True,
            on_release=lambda *_: self.al_presionar(texto),
        )

        if texto == "⌫":

            contenido = FloatLayout()

            icono = MDIcon(
                icon="backspace-outline",
                theme_text_color="Custom",
                text_color=color_texto,
                pos_hint={
                    "center_x": 0.5,
                    "center_y": 0.5
                },
            )

            icono.font_size = "30sp"

            contenido.add_widget(icono)

        else:

            contenido = Label(
                text=texto,
                font_size="30sp",
                color=color_texto,
                bold=tipo in ("op", "igual"),
            )

        tarjeta.add_widget(contenido)

        return tarjeta


    # ==============================================
    # PRESIONAR TECLAS
    # ==============================================

    def al_presionar(self, tecla):

        pantalla = self.root.ids.expresion

        if tecla == "=":
            self.calcular()
            return

        if pantalla.text == "Error":
            pantalla.text = ""

        if tecla == "C":

            pantalla.text = ""

        elif tecla == "⌫":

            pantalla.text = pantalla.text[:-1]

        else:

            if self.recien_calculado and tecla not in OPERADORES:
                pantalla.text = ""

            pantalla.text += tecla

        self.recien_calculado = False

        self.actualizar_vista_previa()


    # ==============================================
    # VISTA PREVIA
    # ==============================================

    def actualizar_vista_previa(self):

        expresion = self.root.ids.expresion.text

        previa = ""

        if expresion:

            try:

                valor = formatear(
                    evaluar(normalizar(expresion))
                )

                if valor != expresion:
                    previa = "= " + valor

            except Exception:
                pass

        self.root.ids.vista_previa.text = previa


    # ==============================================
    # CALCULAR
    # ==============================================

    def calcular(self):

        pantalla = self.root.ids.expresion
        expresion = pantalla.text

        if not expresion or expresion == "Error":
            return

        try:

            resultado = formatear(
                evaluar(normalizar(expresion))
            )

        except Exception:

            pantalla.text = "Error"
            self.root.ids.vista_previa.text = ""
            return

        # GUARDAR OPERACIÓN

        self.historial.append((expresion, resultado))

        pantalla.text = resultado

        self.root.ids.vista_previa.text = ""

        self.recien_calculado = True


    # ==============================================
    # CREAR TARJETA DE HISTORIAL
    # ==============================================

    def crear_item_historial(self, expresion, resultado):

        tarjeta = MDCard(
            orientation="vertical",
            size_hint=(1, None),
            height=dp(88),
            padding=(
                dp(20),
                dp(10),
                dp(20),
                dp(10)
            ),
            radius=[dp(20)],
            md_bg_color=BLANCO,
            elevation=0,
            ripple_behavior=True,
            on_release=lambda *_: self.usar_resultado(resultado),
        )

        tarjeta.add_widget(
            crear_etiqueta(
                expresion,
                "20sp",
                TEXTO_SUAVE
            )
        )

        tarjeta.add_widget(
            crear_etiqueta(
                "= " + resultado,
                "30sp",
                ACENTO,
                negrita=True
            )
        )

        return tarjeta


    # ==============================================
    # MOSTRAR HISTORIAL
    # ==============================================

    def mostrar_historial(self):

        lista = self.root.ids.lista_historial

        lista.clear_widgets()

        for expresion, resultado in reversed(self.historial):

            lista.add_widget(
                self.crear_item_historial(
                    expresion,
                    resultado
                )
            )

        self.root.ids.vacio.opacity = (
            0 if self.historial else 1
        )

        self.root.current = "historial"


    # ==============================================
    # RECUPERAR RESULTADO
    # ==============================================

    def usar_resultado(self, resultado):

        self.root.ids.expresion.text = resultado

        self.recien_calculado = True

        self.root.ids.vista_previa.text = ""

        self.volver()


    # ==============================================
    # BORRAR HISTORIAL
    # ==============================================

    def borrar_historial(self):

        self.historial.clear()

        self.root.ids.lista_historial.clear_widgets()

        self.root.ids.vacio.opacity = 1


    # ==============================================
    # VOLVER A CALCULADORA
    # ==============================================

    def volver(self):

        self.root.current = "calc"


# --------------------------------------------------
# EJECUTAR APLICACIÓN
# --------------------------------------------------

Calculadora().run()
