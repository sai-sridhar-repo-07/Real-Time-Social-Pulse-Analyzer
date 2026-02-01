class BaseScraper:
    def fetch(self):
        raise NotImplementedError

    def parse(self):
        raise NotImplementedError

    def save(self):
        raise NotImplementedError
