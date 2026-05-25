import uuid
from typing import List, Dict, Optional

class StudentService:
    """
    Serviço responsável por gerenciar as operações de CRUD de estudantes em memória.
    """

    def __init__(self):
        # Utiliza um dicionário em memória onde a chave é o ID do estudante
        self._students: Dict[str, dict] = {}

    def create(self, name: str, email: str, age: int) -> dict:
        """
        Cadastra um novo estudante no sistema.

        :param name: Nome completo do estudante.
        :param email: Endereço de e-mail do estudante.
        :param age: Idade do estudante.
        :return: Dicionário contendo os dados do estudante criado, incluindo o ID gerado.
        """
        student_id = str(uuid.uuid4())[:8]  # Gera um ID único curto
        new_student = {
            "id": student_id,
            "name": name,
            "email": email,
            "age": age
        }
        self._students[student_id] = new_student
        return new_student

    def find_all(self) -> List[dict]:
        """
        Retorna a lista de todos os estudantes cadastrados.

        :return: Lista de dicionários com os dados dos estudantes.
        """
        return list(self._students.values())

    def find_by_id(self, student_id: str) -> Optional[dict]:
        """
        Busca um estudante específico pelo seu ID.

        :param student_id: Identificador único do estudante.
        :return: Dicionário do estudante ou None se não for encontrado.
        """
        return self._students.get(student_id)

    def update(self, student_id: str, data: dict) -> dict:
        """
        Atualiza os dados de um estudante existente.

        :param student_id: ID do estudante a ser atualizado.
        :param data: Dicionário contendo os campos que serão atualizados.
        :return: Dicionário do estudante atualizado.
        :raises ValueError: Caso o estudante não seja encontrado.
        """
        if student_id not in self._students:
            raise ValueError("Student not found")
        
        # Atualiza os dados mantendo o ID original
        self._students[student_id].update(data)
        self._students[student_id]["id"] = student_id
        return self._students[student_id]

    def delete(self, student_id: str) -> bool:
        """
        Remove um estudante do sistema com base no ID.

        :param student_id: ID do estudante a ser removido.
        :return: True se removido com sucesso.
        :raises ValueError: Caso o estudante não seja encontrado.
        """
        if student_id not in self._students:
            raise ValueError("Student not found")
        
        del self._students[student_id]
        return True