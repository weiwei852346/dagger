import dagger
import sys
import asyncio


async def main():
    async with dagger.Connection(dagger.Config(log_output=sys.stdout)) as client:
        src = client.host().directory(".")

        base = (
            client.container()
            .from_("docker.m.daocloud.io/library/nginx:alpine")
            .with_exec([
                "sh", "-c",
                "sed -i 's/dl-cdn.alpinelinux.org/mirrors.aliyun.com/g' /etc/apk/repositories"
            ])
            .with_exec(["apk", "add", "--no-cache", "python3", "py3-pip", "py3-virtualenv"])
            .with_workdir("/app")
        )

        python = (
            base
            .with_directory("/app", src)
            .with_env_variable("PIP_INDEX_URL", "https://pypi.tuna.tsinghua.edu.cn/simple")
            .with_env_variable("PIP_TRUSTED_HOST", "pypi.tuna.tsinghua.edu.cn")
            .with_exec(["python3", "-m", "venv", "/opt/venv"])
            .with_env_variable("PATH", "/opt/venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin")
            .with_exec(["pip", "install", "--no-cache-dir", "-r", "requirements.txt"])
        )

        pytest = python.with_exec(["python", "-m", "pytest", "-v"])

        print("\n=== Running Tests ===")
        print(await pytest.stdout())

        print("\n=== Build Complete ===")


if __name__ == "__main__":
    asyncio.run(main())
