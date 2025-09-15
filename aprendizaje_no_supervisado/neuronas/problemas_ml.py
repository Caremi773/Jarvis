import re
import numpy as np
from sentence_transformers import SentenceTransformer, util

# Clase para problemas de aprendizaje no supervisado con neuronas
class NeuronaProblemasNoSupervisado:
    def __init__(self):
        self.problemas_conocidos = []
        self.modelo = SentenceTransformer('paraphrase-MiniLM-L6-v2')  # Embeddings BERT ligeros

    def agregar_problema(self, problema_texto, solucion):
        """
        Guarda un problema ejemplo como 'experiencia aprendida'.
        """
        emb = self.modelo.encode(problema_texto, convert_to_tensor=True)
        self.problemas_conocidos.append({
            'texto': problema_texto,
            'solucion': solucion,
            'embedding': emb
        })

    def resolver_problema(self, nuevo_texto):
        """
        Busca un problema similar aprendido y adapta nombres y valores numéricos.
        """
        if not self.problemas_conocidos:
            return "Aún no he aprendido ningún problema."

        nuevo_emb = self.modelo.encode(nuevo_texto, convert_to_tensor=True)

        # Encontrar la mayor similitud coseno
        similitudes = []
        for problema in self.problemas_conocidos:
            score = float(util.cos_sim(nuevo_emb, problema['embedding']))
            similitudes.append((score, problema))

        similitudes.sort(reverse=True, key=lambda x: x[0])
        mejor_match = similitudes[0]

        if mejor_match[0] < 0.5:
            return "No encontré un problema suficientemente similar."

        problema_viejo = mejor_match[1]['texto']
        solucion_vieja = mejor_match[1]['solucion']

        nombres_viejos = self._extraer_nombres(problema_viejo)
        nombres_nuevos = self._extraer_nombres(nuevo_texto)

        numeros_viejos = self._extraer_numeros(problema_viejo)
        numeros_nuevos = self._extraer_numeros(nuevo_texto)

        # Reemplazar nombres en solución
        solucion_adaptada = solucion_vieja
        for i in range(min(len(nombres_viejos), len(nombres_nuevos))):
            solucion_adaptada = solucion_adaptada.replace(nombres_viejos[i], nombres_nuevos[i])

        # Recalcular si es posible
        if len(numeros_viejos) >= 2 and len(numeros_nuevos) >= 2:
            multiplicador = numeros_nuevos[0]
            base = numeros_nuevos[1]
            resultado = multiplicador * base
            solucion_adaptada = re.sub(r"\d+.*=\s*\d+", f"{multiplicador} x {base} = {resultado}", solucion_adaptada)

        return f"Basado en mi experiencia, la solución es:\n{solucion_adaptada}"
    
    def _extraer_nombres(self, texto):
        """
        Extrae palabras con mayúscula inicial como posibles nombres.
        """
        return re.findall(r'\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+\b', texto)
    
    def _extraer_numeros(self, texto):
        """
        Extrae números enteros desde el texto.
        """
        return list(map(int, re.findall(r'\b\d+\b', texto)))