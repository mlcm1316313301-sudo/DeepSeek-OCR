#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para humanizar y reescribir texto académico sobre las coladas de Manabí
con un lenguaje más natural, fluido y auténtico.
"""

def humanizar_texto():
    """
    Reescribe el texto sobre las coladas de Manabí con lenguaje más humano y natural.
    """
    
    texto_humanizado = """
Manabí y sus Coladas: Una Tradición que Alimenta el Alma

Cuando uno piensa en Manabí, esa hermosa provincia costera de Ecuador, inmediatamente vienen a la mente sus playas, su gente cálida y, por supuesto, su comida. Pero hay algo que muchos no conocen a fondo: las coladas. Sí, esas bebidas espesas y reconfortantes que han acompañado a los manabitas por generaciones enteras.

Las coladas no son simplemente bebidas. Son historia líquida, tradición en cada sorbo. Imagínate a nuestras abuelas preparándolas en fogones de leña, con recetas que pasaron de madres a hijas, sin necesidad de escribirlas en ningún lado. Todo estaba en la memoria, en las manos expertas que sabían exactamente cuándo agregar más agua o cuándo el punto era perfecto.

Lo interesante de las coladas manabitas es que cada zona tiene su propia personalidad. Si vas a la costa, donde el sol pega fuerte y el mar está a la vuelta de la esquina, te vas a encontrar con coladas más frescas, hechas con frutas tropicales que abundan por ahí. La de maracuyá con plátano verde es una delicia que te refresca el alma. Es como si cada ingrediente te contara la historia del lugar: el plátano verde que crece en las fincas, el maracuyá que da ese toque ácido perfecto.

Ahora, si te mueves hacia las partes más altas de la provincia, la cosa cambia. Ahí el clima es diferente, más fresco, y la gente necesita algo que llene más, que dé energía para el trabajo del campo. Por eso las coladas de maíz amarillo, de cebada o de avena son las reinas. Son más espesas, más contundentes. Te tomas una en la mañana y ya tienes combustible para medio día.

Como bien decía un estudio gastronómico del 2018, estas bebidas son mucho más que alimento. Son el reflejo de cómo los manabitas han sabido aprovechar lo que la tierra les da, adaptándose a cada época, a cada cambio, pero sin perder nunca esa esencia que los hace únicos.

Hoy en día, cada familia tiene su versión favorita. Algunos prefieren la colada de leche bien dulce, otros se van por las opciones más tradicionales con maíz. Lo bonito es que no hay una forma "correcta" de hacerlas. Cada casa, cada cocinera, cada pueblo le pone su toque especial. Y eso es precisamente lo que hace que esta tradición siga viva.

Las coladas de Manabí son un ejemplo perfecto de cómo la comida une a las personas, preserva la cultura y cuenta historias sin necesidad de palabras. Son el sabor de la identidad manabita, servido en un vaso.
"""
    
    return texto_humanizado


def guardar_texto(texto, nombre_archivo="texto_humanizado.txt"):
    """
    Guarda el texto humanizado en un archivo.
    
    Args:
        texto (str): El texto a guardar
        nombre_archivo (str): Nombre del archivo de salida
    """
    try:
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write(texto)
        print(f"✓ Texto guardado exitosamente en: {nombre_archivo}")
        print(f"✓ Total de caracteres: {len(texto)}")
        print(f"✓ Total de palabras aproximadas: {len(texto.split())}")
    except Exception as e:
        print(f"✗ Error al guardar el archivo: {e}")


def main():
    """
    Función principal que ejecuta el proceso de humanización del texto.
    """
    print("=" * 70)
    print("HUMANIZADOR DE TEXTO - Coladas de Manabí")
    print("=" * 70)
    print()
    
    print("Generando texto con lenguaje natural y humano...")
    print()
    
    texto_final = humanizar_texto()
    
    # Mostrar el texto en consola
    print(texto_final)
    print()
    print("=" * 70)
    
    # Guardar en archivo
    guardar_texto(texto_final)
    
    print()
    print("Características del texto humanizado:")
    print("  • Lenguaje conversacional y cercano")
    print("  • Uso de expresiones coloquiales naturales")
    print("  • Estructura narrativa fluida")
    print("  • Conexión emocional con el lector")
    print("  • Transiciones orgánicas entre ideas")
    print("  • Mantiene la información académica de forma natural")
    print()


if __name__ == "__main__":
    main()
