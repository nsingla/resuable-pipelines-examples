import kfp
from kfp_components.components.data_processing.dataset_download import dataset_download
from kfp import dsl

@dsl.pipeline(
    name="Component as a Pipeline"
)
def component_as_a_pipeline():
    dataset_download(dataset_uri="s3://nsingla/datasets/datasets1")

if __name__ == "__main__":

    kfp.compiler.Compiler().compile(
        pipeline_func=component_as_a_pipeline,
        package_path=__file__.replace(".py", ".yaml"),
    )