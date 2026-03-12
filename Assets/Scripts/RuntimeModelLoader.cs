using UnityEngine;
using GLTFast;
using System.IO;

public class RuntimeModelLoader : MonoBehaviour
{
    async void Start()
    {
        // Path to the model inside StreamingAssets
        string modelPath = Path.Combine(Application.streamingAssetsPath, "user_model.glb");

        // Create GLTF loader
        var gltf = new GltfImport();

        // Load the model
        bool success = await gltf.Load(modelPath);

        if (success)
        {
            // Create container for the model
            GameObject model = new GameObject("UserModel");

            // Instantiate the model
            gltf.InstantiateMainScene(model.transform);

            // Parent it to the placeholder object
            model.transform.SetParent(transform);

            // Reset position so it appears at the placeholder location
            model.transform.localPosition = Vector3.zero;

            Debug.Log("Model loaded successfully");
        }
        else
        {
            Debug.LogError("Failed to load the GLB model");
        }
    }
}