class ErroModulo(Exception):
    """Uma etapa falhou e o vídeo para, sem publicar."""


class GateReprovado(Exception):
    """O vídeo não passou nas checagens."""

    def __init__(self, motivos):
        self.motivos = list(motivos)
        super().__init__("; ".join(self.motivos))
