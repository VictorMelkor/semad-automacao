from typing import List, Optional

from pydantic import BaseModel


class AutoInfracao(BaseModel):
    """
    Representa os dados estruturados de um auto de infração associado
    ao processo ambiental.
    """

    numero: Optional[str] = None
    local: Optional[str] = None
    tamanho: Optional[float] = None
    sei: Optional[str] = None
    embargo: Optional[bool] = None


class Processo(BaseModel):
    """
    Representa a estrutura dos dados extraídos de um processo ambiental.

    O modelo reúne informações gerais do processo, dados relacionados
    à fiscalização, áreas identificadas, características ambientais e
    os autos de infração associados.
    """

    codigo_alerta: Optional[str] = None
    plataforma_alerta: Optional[str] = None
    numero_acao_fiscalizacao: Optional[str] = None
    orgao_fiscalizador: Optional[str] = None
    data_acao: Optional[str] = None
    car: Optional[str] = None

    area_fora_rl_app: Optional[float] = None
    area_rl: Optional[float] = None
    area_app: Optional[float] = None
    area_danificar: Optional[float] = None
    area_arvores_isoladas: Optional[float] = None

    fitofisionomia: Optional[str] = None
    unidade_conservacao: Optional[str] = None
    tipo_acao: Optional[str] = None
    descricao: Optional[str] = None

    autos: List[AutoInfracao] = []