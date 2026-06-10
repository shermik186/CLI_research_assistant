from unittest.mock import Mock
from unittest.mock import patch, MagicMock
from assistant import get_response


def test_history_append():
    history = []
    question = "What is RAG"

    history.append({"role":"user","content":question})
    assert len(history) == 1
    assert history[0]["role"] == "user"
    assert history[0]["content"] == question

def test_get_response_called_with_history():
    history = [{"role": "user", "content": "What is RAG?"}]

    mock_response = MagicMock()
    mock_response.output_text = "RAG stands for retrieval augmented generation"

    with patch("assistant.client.responses.create",return_value=mock_response) as mock_create:
        response = get_response(history)

        mock_create.assert_called_once_with(
            model="gpt-5.4-mini",
            input=history,
            store=False,
            include=["reasoning.encrypted_content"],

        )