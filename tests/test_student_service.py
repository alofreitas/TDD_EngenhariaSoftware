import unittest
from app.student_service import StudentService

class TestStudentService(unittest.TestCase):

    def setUp(self):
        """Executado antes de cada teste para garantir um ambiente limpo."""
        self.service = StudentService()

    def test_create_student(self):
        """Deve criar um estudante com ID automático (CREATE)"""
        result = self.service.create("Ana Silva", "ana@escola.com", 21)
        
        self.assertIn("id", result)
        self.assertEqual(result["name"], "Ana Silva")
        self.assertEqual(len(self.service.find_all()), 1)

    def test_find_all_students(self):
        """Deve listar todos os estudantes cadastrados (READ)"""
        self.service.create("Carlos", "carlos@test.com", 25)
        self.service.create("Mariana", "mariana@test.com", 22)
        
        lista = self.service.find_all()
        self.assertEqual(len(lista), 2)

    def test_find_by_id(self):
        """Deve buscar um estudante pelo ID (READ BY ID)"""
        created = self.service.create("Julia", "julia@test.com", 20)
        found = self.service.find_by_id(created["id"])
        
        self.assertIsNotNone(found)
        self.assertEqual(found["name"], "Julia")

    def test_update_student(self):
        """Deve atualizar os dados do estudante (UPDATE)"""
        created = self.service.create("Marcos", "marcos@test.com", 30)
        updated = self.service.update(created["id"], {"age": 31})
        
        self.assertEqual(updated["age"], 31)
        self.assertEqual(self.service.find_by_id(created["id"])["age"], 31)

    def test_update_student_not_found(self):
        """Deve lançar erro ao tentar atualizar ID inexistente"""
        with self.assertRaises(ValueError):
            self.service.update("id-invalido", {"name": "Fantasma"})

    def test_delete_student(self):
        """Deve remover o estudante da memória (DELETE)"""
        created = self.service.create("Lucas", "lucas@test.com", 19)
        success = self.service.delete(created["id"])
        
        self.assertTrue(success)
        self.assertIsNone(self.service.find_by_id(created["id"]))

if __name__ == "__main__":
    unittest.main()