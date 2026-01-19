import argparse
import shlex
import shutil
import subprocess
import sys

from .config_manager import ConfigManager


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="clip_helper")

    parser.add_argument(
        "--config_file_path",
        required=True,
        help="Path to the configuration file (required)",
    )

    subparsers = parser.add_subparsers(dest="subcommand", required=True)

    # llama-server subcommand (first positional argument)
    llama_parser = subparsers.add_parser("llama-server", help="Run the llama server")

    return parser


def run_llamacpp_server(configManager: ConfigManager) -> None:
    host = configManager.get_llm_host()
    port = configManager.get_llm_port()
    api_key = configManager.get_llm_api_key()
    model = configManager.get_llm_model_name()

    exe = shutil.which("llama-server")

    if exe is None:
        raise FileNotFoundError("llama-server executable not found in PATH")

    cmd = [
        exe,
        "--host",
        host,
        "--port",
        str(port),
        "--hf-repo",
        model,
        "--api-key",
        api_key,
    ]

    print("Launching llama server:", shlex.join(cmd))
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(f"llama-server exited with code {exc.returncode}") from exc


def main(argv=None) -> None:
    argv = argv if argv is not None else sys.argv[1:]
    parser = create_parser()
    args = parser.parse_args(argv)

    configManager = ConfigManager(args.config_file_path)

    if args.subcommand == "llama-server":
        run_llamacpp_server(configManager)


if __name__ == "__main__":
    main()
