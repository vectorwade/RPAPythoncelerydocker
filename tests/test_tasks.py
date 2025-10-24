from unittest.mock import patch
from automopy.tasks import download_file_task

def test_download_file_task_success():
    # patch onde a função é USADA
    with patch("automopy.tasks.download_file", return_value="File downloaded successfully") as mock:
        res = download_file_task.apply(args=["http://example.com/file.txt"])
        assert res.successful()
        assert res.result == "File downloaded successfully"
        mock.assert_called_once_with("http://example.com/file.txt")

def test_download_file_task_failure():
    with patch("automopy.tasks.download_file", side_effect=Exception("Download failed")) as mock:
        res = download_file_task.apply(args=["http://example.com/file.txt"])
        assert res.failed()
        assert isinstance(res.result, Exception)
        mock.assert_called_once_with("http://example.com/file.txt")
