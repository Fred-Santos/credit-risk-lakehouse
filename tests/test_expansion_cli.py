"""Os recibos redirecionados pelo README precisam ser JSON válido, mesmo com progresso."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import MagicMock, patch

from scripts import build_expansion_bronze, run_expansion


class ExpansionCliTests(unittest.TestCase):
    def check_receipt(self, module, argv, builder_name, result):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            spark = MagicMock()
            spark._jvm.java.lang.Runtime.getRuntime().maxMemory.return_value = 8 * 1024**3
            stdout, stderr = io.StringIO(), io.StringIO()

            def build(*args, **kwargs):
                print('Tabela aprovada: progresso do builder', flush=True)
                return result, False

            with patch.object(module, '__file__', str(root / 'scripts' / 'command.py')), \
                    patch.object(module, 'load_spark_settings', return_value={
                        'config': {'spark.sql.shuffle.partitions': '4'}}), \
                    patch.object(module, 'create_spark_session', return_value=spark), \
                    patch.object(module, builder_name, side_effect=build), \
                    patch('sys.argv', argv), redirect_stdout(stdout), redirect_stderr(stderr):
                module.main()
            receipt = json.loads(stdout.getvalue())
            self.assertEqual(receipt['status'], 'passed')
            self.assertIn('progresso do builder', stderr.getvalue())
            self.assertNotIn('progresso do builder', stdout.getvalue())
            spark.stop.assert_called_once()
            return receipt

    def test_bronze_stdout_can_be_parsed_by_readme_json_field(self):
        with patch.object(build_expansion_bronze, 'load_files', return_value=({}, [])), \
                patch.object(build_expansion_bronze, 'load_temporal_policy', return_value={}):
            receipt = self.check_receipt(build_expansion_bronze, ['build_expansion_bronze'],
                'build_temporal_bronze', {'selection_id': 'a' * 24, 'status': 'passed',
                    'population': {}, 'tables': {'train_base': {'bronze_rows': 3}}})
        self.assertEqual(receipt['selection_id'], 'a' * 24)

    def test_silver_stdout_can_be_parsed_by_readme_json_field(self):
        receipt = self.check_receipt(run_expansion,
            ['run_expansion', 'silver', '--bronze-id', 'a' * 24],
            'build_silver', {'id': 'b' * 24, 'status': 'passed'})
        self.assertEqual(receipt['id'], 'b' * 24)
