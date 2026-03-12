using UnityEngine;

public class ModelLoader : MonoBehaviour
{
    public GameObject modelPrefab;

    void Start()
    {
        if (modelPrefab != null)
        {
            Instantiate(modelPrefab, new Vector3(0,0,0.5f), Quaternion.identity);
        }
    }
}
