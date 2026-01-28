import kfp
from kfp_components.components.data_processing.dataset_download import dataset_download
from kfp_components.components.training.finetuning import train_model
from kfp import dsl

@dsl.pipeline(
    name="Pipeline using reusable components",
    pipeline_config=dsl.PipelineConfig(
        workspace=dsl.WorkspaceConfig(
            size="50Gi",
            kubernetes=dsl.KubernetesWorkspaceConfig(
                pvcSpecPatch={
                    "accessModes": ["ReadWriteMany"],
                    "storageClassName": "nfs-csi",
                }
            ),
        ),
    )
)
def pipeline_from_reusable_components():
    data = dataset_download(pvc_mount_path=dsl.WORKSPACE_PATH_PLACEHOLDER, dataset_uri="s3://nsingla/datasets/datasets1")
    train_model(dataset=data.outputs["train_dataset"])

if __name__ == "__main__":

    kfp.compiler.Compiler().compile(
        pipeline_func=pipeline_from_reusable_components,
        package_path=__file__.replace(".py", ".yaml"),
    )