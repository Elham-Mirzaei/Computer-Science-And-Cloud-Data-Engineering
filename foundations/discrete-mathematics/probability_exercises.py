def calculate_error_rate(total_record, error_record):
    if total_record == 0:
        return 0
    if error_record == 0:
        return 0
    if error_record > total_record:
        raise ValueError("Error records cannot exceed total records")
    if error_record < 0 or total_record < 0:
        raise ValueError("Records cannot be negative")
    error_rate = (error_record/total_record)*100
    return round(error_rate, 2)



def calculate_error_rate(total_records, error_records):
    if total_records < 0 or error_records < 0:
        raise ValueError("Records cannot be negative")

    if error_records > total_records:
        raise ValueError("Error records cannot exceed total records")

    if total_records == 0:
        return 0

    error_rate = (error_records / total_records) * 100
    return round(error_rate, 2)


def calculate_pipeline_reliability(
    energy_production_api,
    weather_api,
    electricity_price_api
):
    probabilities = [
        energy_production_api,
        weather_api,
        electricity_price_api
    ]

    if not all(0 <= probability <= 1 for probability in probabilities):
        raise ValueError("Probabilities must be between 0 and 1")

    success_probability = (
        energy_production_api
        * weather_api
        * electricity_price_api
        * 100
    )

    return round(success_probability, 2)


print("Error rate:", calculate_error_rate(200, 12), "%")

print(
    "Pipeline reliability:",
    calculate_pipeline_reliability(0.98, 0.95, 0.90),
    "%"
)