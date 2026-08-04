nombre_plan = "Familiar"
precio_mensual = 1200.0
meses = 12
precio_mensual_texto = f"${precio_mensual:,.2f}"

print(f"El plan {nombre_plan} cuesta ${precio_mensual:,.2f} al mes. Costo anual: ${precio_mensual * meses:,.2f}")
print(f"{'Plan':<12}|{'Precio':>11}")
print(f"{nombre_plan:<12}|{precio_mensual_texto:>11}")


