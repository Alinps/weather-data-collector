
import main


def test_main_collects_displays_and_exports_weather(monkeypatch, capsys):
    successful_results = [
        {
            "city": "Kochi",
            "temperature": 29.5,
            "humidity": 78,
            "description": "light rain",
            "wind_speed": 3.5,
        }
    ]
    failed_results = []

    export_called = {}

    monkeypatch.setattr(
        main,
        "get_city_input",
        lambda: ["Kochi"],
    )

    monkeypatch.setattr(
        main,
        "collect_weather_for_cities",
        lambda cities: (successful_results, failed_results),
    )

    monkeypatch.setattr(
        main,
        "display_weather_report",
        lambda successful, failed: None,
    )

    def mock_export(results, output_dir):
        export_called["results"] = results
        export_called["output_dir"] = output_dir
        return output_dir / "weather_report_test.csv"

    monkeypatch.setattr(
        main,
        "export_weather_to_csv",
        mock_export,
    )

    main.main()

    captured = capsys.readouterr()

    assert export_called["results"] == successful_results
    assert export_called["output_dir"] == main.OUTPUT_DIR
    assert "exported successfully" in captured.out


def test_main_skips_export_when_no_successful_results(
    monkeypatch,
    capsys,
):
    monkeypatch.setattr(
        main,
        "get_city_input",
        lambda: ["InvalidCity"],
    )

    monkeypatch.setattr(
        main,
        "collect_weather_for_cities",
        lambda cities: ([], [{"city": "InvalidCity", "error": "Not found"}]),
    )

    monkeypatch.setattr(
        main,
        "display_weather_report",
        lambda successful, failed: None,
    )

    def unexpected_export(*args, **kwargs):
        raise AssertionError("Export should not be called.")

    monkeypatch.setattr(
        main,
        "export_weather_to_csv",
        unexpected_export,
    )

    main.main()

    captured = capsys.readouterr()

    assert "No successful weather records to export." in captured.out


def test_main_handles_csv_export_failure(
    monkeypatch,
    capsys,
):
    successful_results = [
        {
            "city": "Kochi",
            "temperature": 29.5,
            "humidity": 78,
            "description": "light rain",
            "wind_speed": 3.5,
        }
    ]

    monkeypatch.setattr(
        main,
        "get_city_input",
        lambda: ["Kochi"],
    )

    monkeypatch.setattr(
        main,
        "collect_weather_for_cities",
        lambda cities: (successful_results, []),
    )

    monkeypatch.setattr(
        main,
        "display_weather_report",
        lambda successful, failed: None,
    )

    def failed_export(*args, **kwargs):
        raise PermissionError("Permission denied")

    monkeypatch.setattr(
        main,
        "export_weather_to_csv",
        failed_export,
    )

    main.main()

    captured = capsys.readouterr()

    assert "Weather data collected, but CSV export failed" in captured.out
