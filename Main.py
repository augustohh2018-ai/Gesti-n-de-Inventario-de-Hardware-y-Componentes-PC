import json

def generar_indice_limpio(lista_hardware):
    """
    Filtra componentes obsoletos o con stock negativo y los indexa por SN.
    """
    diccionario_indice = {}
    cantidad_descartados = 0
    
    for item in lista_hardware:
        # Filtro: descartar si es obsoleto o stock negativo [cite: 15]
        if item["estado"] == "obsoleto" or item["stock"] < 0:
            cantidad_descartados += 1
            continue
        
        # Indexación por codigo_sn [cite: 16]
        sn = item["codigo_sn"]
        diccionario_indice[sn] = item
        
    return diccionario_indice, cantidad_descartados # [cite: 17]


def proyectar_ingresos(indice_hardware):
    """
    Filtra por categorías específicas, calcula valor potencial y ordena.
    """
    proyeccion = []
    categorias_validas = ["Tarjetas Gráficas", "Procesadores"]
    
    for item in indice_hardware.values():
        if item["categoria"] in categorias_validas:
            # Copiamos para no modificar el original todavía
            componente = item.copy()
            # Cálculo de valor potencial [cite: 20]
            componente["valor_total_potencial"] = componente["stock"] * componente["precio_unitario"]
            proyeccion.append(componente)
    
    # Ordenamiento doble: Valor Total (Desc) y Marca (Asc) 
    # Usamos una tupla en el key: (-valor para descendente, marca para ascendente)
    proyeccion_ordenada = sorted(
        proyeccion, 
        key=lambda x: (-x["valor_total_potencial"], x["marca"])
    )
    
    return proyeccion_ordenada # [cite: 23]


def formatear_catalogo_web(indice_hardware):
    """
    Agrupa por categorías y añade etiquetas de escasez.
    """
    catalogo = {}
    
    for item in indice_hardware.values():
        categoria = item["categoria"]
        
        # Preparar el producto (copia para no alterar el original)
        producto = item.copy()
        
        # Etiqueta de escasez: True si stock < 3 [cite: 30, 31]
        producto["etiqueta_escasez"] = True if producto["stock"] < 3 else False
        
        # Eliminar la clave 'categoria' del anidado para evitar redundancia [cite: 29]
        producto.pop("categoria")
        
        # Agrupar en el nuevo diccionario [cite: 27, 28]
        if categoria not in catalogo:
            catalogo[categoria] = []
        catalogo[categoria].append(producto)
        
    return catalogo


# --- EJECUCIÓN DEL SCRIPT ---

lista_hardware = [
    {"codigo_sn": "SN-001", "nombre": "RTX 4080", "precio_unitario": 1200.0, "stock": 5, "categoria": "Tarjetas Gráficas", "estado": "activo", "marca": "Asus"},
    {"codigo_sn": "SN-002", "nombre": "i9-13900K", "precio_unitario": 600.0, "stock": 2, "categoria": "Procesadores", "estado": "activo", "marca": "Intel"},
    {"codigo_sn": "SN-003", "nombre": "RTX 3060", "precio_unitario": 350.0, "stock": -1, "categoria": "Tarjetas Gráficas", "estado": "activo", "marca": "MSI"},
    {"codigo_sn": "SN-004", "nombre": "Monitor 4K", "precio_unitario": 450.0, "stock": 10, "categoria": "Monitores", "estado": "activo", "marca": "LG"},
    {"codigo_sn": "SN-005", "nombre": "Ryzen 7 5800X", "precio_unitario": 300.0, "stock": 8, "categoria": "Procesadores", "estado": "activo", "marca": "AMD"},
    {"codigo_sn": "SN-006", "nombre": "Teclado Mecánico", "precio_unitario": 100.0, "stock": 15, "categoria": "Periféricos", "estado": "obsoleto", "marca": "Razer"},
    {"codigo_sn": "SN-007", "nombre": "RX 7900 XTX", "precio_unitario": 1000.0, "stock": 2, "categoria": "Tarjetas Gráficas", "estado": "activo", "marca": "Gigabyte"},
    {"codigo_sn": "SN-008", "nombre": "i5-12400", "precio_unitario": 200.0, "stock": 20, "categoria": "Procesadores", "estado": "activo", "marca": "Intel"},
    {"codigo_sn": "SN-009", "nombre": "RTX 4090", "precio_unitario": 2000.0, "stock": 1, "categoria": "Tarjetas Gráficas", "estado": "activo", "marca": "Nvidia"},
    {"codigo_sn": "SN-010", "nombre": "Mouse Gamer", "precio_unitario": 50.0, "stock": 30, "categoria": "Periféricos", "estado": "activo", "marca": "Logitech"}
]

try:
    # A. Limpieza
    indice, descartados = generar_indice_limpio(lista_hardware)
    print(f"--- Limpieza Completada ---")
    print(f"Elementos descartados: {descartados}\n")

    # B. Análisis y Ordenamiento
    proyeccion = proyectar_ingresos(indice)
    print(f"--- Proyección de Ingresos (Top 3) ---")
    for p in proyeccion[:3]:
        print(f"Producto: {p['nombre']} | Ingreso Potencial: ${p['valor_total_potencial']}")
    print("\n")

    # C. Formato Final
    catalogo_final = formatear_catalogo_web(indice)
    
    # Mostrar con formato legible 
    print(f"--- Catálogo Final Agrupado ---")
    print(json.dumps(catalogo_final, indent=4, ensure_ascii=False))

except Exception as e:
    print(f"Error durante el procesamiento: {e}") #