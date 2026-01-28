import kfp
from kfp.dsl import Model
from kfp_components.components.data_processing.dataset_download import dataset_download
from kfp_components.components.evaluation.lm_eval.component import universal_llm_evaluator
from kfp_components.pipelines.training.sft_minimal.pipeline import sft_minimal_pipeline
from kfp import dsl

@dsl.component
def sft_pipeline_component():
    sft_minimal_pipeline()

@dsl.pipeline(name="SFT Minimal Pipeline",
    pipeline_config=dsl.PipelineConfig(
        workspace=dsl.WorkspaceConfig(size="50Gi",
            kubernetes=dsl.KubernetesWorkspaceConfig(
                pvcSpecPatch={"accessModes": ["ReadWriteMany"],"storageClassName": "nfs-csi",}
            ),
        ),
    )
)
def yoda_pipeline():
    sft_pipeline_component() # Ideally pipeline should return Output[Artifact], and then you can just the artifact uri to download to workspace
    # Lets assume that the above pipeline uploaded a trained model to s3
    model_uri = "s3://nsingla/sft/model"
    imported_model = dsl.importer(
        artifact_uri=model_uri,
        artifact_class=Model,
        reimport=False,
        download_to_workspace=True # This is not avialable in RHOAI yet
    )
    data_set = dataset_download(pvc_mount_path=dsl.WORKSPACE_PATH_PLACEHOLDER, dataset_uri="s3://nsingla/datasets/datasets1")
    new_model = universal_llm_evaluator(eval_dataset=data_set.outputs["eval_dataset"], model_artifact=imported_model.output)


if __name__ == "__main__":

    kfp.compiler.Compiler().compile(
        pipeline_func=yoda_pipeline,
        package_path=__file__.replace(".py", ".yaml"),
    )