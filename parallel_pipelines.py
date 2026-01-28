import kfp
from kfp_components.pipelines.training.sft_minimal.pipeline \
    import sft_minimal_pipeline
from kfp import dsl

@dsl.pipeline(name="SFT Minimal Pipeline")
def sft_pipeline():
    data_to_process = ["s3://nsingla/data1", "s3://nsingla/data2"]
    with dsl.ParallelFor(items=data_to_process, name="parallel-runs") as item:
        sft_minimal_pipeline(phase_01_dataset_man_data_uri=item)

if __name__ == "__main__":

    kfp.compiler.Compiler().compile(
        pipeline_func=sft_minimal_pipeline,
        package_path=__file__.replace(".py", ".yaml"),
    )