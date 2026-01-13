from src.integrations import FetcherFactory, OpenAIFetcher, AnthropicFetcher

def test_fetcher_factory():
    openai = FetcherFactory.get_fetcher("OpenAI")
    assert isinstance(openai, OpenAIFetcher)
    
    anthropic = FetcherFactory.get_fetcher("Anthropic")
    assert isinstance(anthropic, AnthropicFetcher)
    
    none = FetcherFactory.get_fetcher("None")
    assert none is None
    print("Factory tests passed.")

def test_openai_fetcher_mock():
    # We can't actually hit the API without a key, but we can verify it returns error dict
    openai = FetcherFactory.get_fetcher("OpenAI")
    result = openai.fetch_usage("invalid_key")
    # Should be error
    assert "error" in result
    print("OpenAI Mock test passed (correctly handled invalid key).")

if __name__ == "__main__":
    test_fetcher_factory()
    test_openai_fetcher_mock()
