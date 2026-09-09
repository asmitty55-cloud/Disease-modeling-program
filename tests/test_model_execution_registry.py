from model_execution_registry import ModelExecutionRegistry, ExecutionDefinition


def test_execution_registry_registers_and_executes_existing_handlers():
    calls = []

    def delia_handler(**kwargs):
        calls.append(("delia", kwargs["model_id"]))
        return {"status": "ok", "model_id": kwargs["model_id"]}

    def blight_handler(**kwargs):
        calls.append(("blight", kwargs["model_id"]))
        return {"status": "ok", "model_id": kwargs["model_id"]}

    registry = ModelExecutionRegistry()
    registry.register(ExecutionDefinition(model_id="delia", handler=delia_handler, output_file="delia.json"))
    registry.register(ExecutionDefinition(model_id="blight", handler=blight_handler, output_file="blight.json"))

    assert registry.get("delia").output_file == "delia.json"
    assert registry.get("blight").output_file == "blight.json"

    delia_result = registry.execute("delia", model_id="delia")
    blight_result = registry.execute("blight", model_id="blight")

    assert delia_result["status"] == "ok"
    assert blight_result["status"] == "ok"
    assert calls == [("delia", "delia"), ("blight", "blight")]
