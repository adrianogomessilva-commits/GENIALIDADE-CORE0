
class SystemConfig:
    def __init__(
        self,
        system_name="GENIALIDADE CORE0",
        version="0.2.0",
        environment="development",
        debug=False
    ):
        self.system_name = system_name
        self.version = version
        self.environment = environment
        self.debug = debug

        self.validate()

    def validate(self):
        if not isinstance(self.system_name, str) or not self.system_name.strip():
            raise ValueError("Nome do sistema inválido")

        if not isinstance(self.version, str) or not self.version.strip():
            raise ValueError("Versão inválida")

        if self.environment not in (
            "development",
            "testing",
            "production"
        ):
            raise ValueError("Ambiente inválido")

        if type(self.debug) is not bool:
            raise ValueError("Debug deve ser booleano")

        return True

    def to_dict(self):
        return {
            "system_name": self.system_name,
            "version": self.version,
            "environment": self.environment,
            "debug": self.debug
        }
